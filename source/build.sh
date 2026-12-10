#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 GROTAXE
# GROTAXE MVX
# Native RISC-V source build

set -euo pipefail
umask 022

export LC_ALL=C

ROOT=$(dirname "$(realpath -- "${BASH_SOURCE[0]}")")

if [ "$#" -ne 1 ]; then
    echo "Usage: ./build.sh NEW_OUTPUT_DIRECTORY" >&2
    exit 2
fi

test "$(uname -s)" = Linux
test "$(uname -m)" = riscv64

if [ "$(id -u)" -eq 0 ]; then
    echo "[ERROR] Build as a regular user" >&2
    exit 1
fi

for tool in \
    gcc ld meson ninja python3 pkg-config \
    patch tar gzip sha256sum readelf ldd
do
    command -v "$tool" >/dev/null || {
        echo "[ERROR] Missing build dependency: $tool"
        exit 1
    }
done

(
    cd "$ROOT"
    sha256sum -c SHA256SUMS
)

OUT=$(realpath -m -- "$1")

case "$OUT" in
    "$ROOT"|"$ROOT"/*)
        echo "[ERROR] Output must be outside source package"
        exit 1
        ;;
esac

if [ -e "$OUT" ] || [ -L "$OUT" ]; then
    echo "[ERROR] Output directory already exists"
    exit 1
fi

mkdir -m 700 -- "$OUT"

SRC="$OUT/gst-plugins-good-1.24.2"
BUILD="$OUT/build"
ARTIFACT="$OUT/artifacts"

mkdir "$ARTIFACT"

export OUT BUILD ARTIFACT

unset LD_LIBRARY_PATH
unset LD_PRELOAD

echo "========== SOURCE EXTRACTION =========="

tar -xzf \
    "$ROOT/upstream/gst-plugins-good-1.24.2.tar.gz" \
    -C "$OUT"

test -f "$SRC/meson.build"

VERSION=$(
    dpkg-parsechangelog \
        -l "$SRC/debian/changelog" \
        -S Version
)

test "$VERSION" = "1.24.2-1ubuntu1.10"

echo "========== PATCH APPLICATION =========="

COUNT=0

while IFS= read -r name; do

    case "$name" in
        ""|*/*|*..*)
            echo "[ERROR] Invalid patch name"
            exit 1
            ;;
    esac

    file="$ROOT/patches/$name"

    test -f "$file"

    LEVEL=""

    for try in 1 0; do

        if patch \
            --dry-run \
            --batch \
            --forward \
            --fuzz=0 \
            -d "$SRC" \
            -p"$try" \
            < "$file" \
            > "$OUT/patch-dry-run.log" 2>&1
        then
            LEVEL="$try"
            break
        fi

    done

    if [ -z "$LEVEL" ]; then
        echo "[ERROR] Cannot apply $name"
        cat "$OUT/patch-dry-run.log"
        exit 1
    fi

    patch \
        --batch \
        --forward \
        --fuzz=0 \
        --no-backup-if-mismatch \
        -d "$SRC" \
        -p"$LEVEL" \
        < "$file" \
        2>&1 | tee "$OUT/$name.log"

    if grep -Eiq \
        'offset [+-]?[0-9]+ lines?|with fuzz|FAILED|Reversed' \
        "$OUT/$name.log"
    then
        echo "[ERROR] Patch requires review"
        exit 1
    fi

    COUNT=$((COUNT + 1))

    echo "[PASS] $name"

done < "$ROOT/patches/series"

test "$COUNT" -eq 7

echo "[PASS] Patch replay: $COUNT/7"

echo "========== BUILD CONFIGURATION =========="

meson setup \
    "$BUILD" "$SRC" \
    --prefix=/usr \
    --libdir=lib/riscv64-linux-gnu \
    --localedir=share/locale \
    --buildtype=release \
    --wrap-mode=nofallback \
    "-Dc_args=-ffile-prefix-map=$OUT=." \
    -Dauto_features=disabled \
    -Dv4l2=enabled \
    -Dv4l2-probe=true \
    -Dv4l2-gudev=enabled \
    -Dv4l2-libv4l2=enabled \
    -Dtests=disabled \
    -Dexamples=disabled \
    -Ddoc=disabled \
    -Dnls=disabled \
    -Dorc=disabled \
    2>&1 | tee "$OUT/meson.log"

echo "========== NATIVE COMPILATION =========="

JOBS=${JOBS:-2}

[[ "$JOBS" =~ ^[1-9][0-9]*$ ]]

TIMEFORMAT='Build time: %3R seconds'

{
    time ninja \
        -C "$BUILD" \
        -j"$JOBS" \
        sys/v4l2/libgstvideo4linux2.so

} 2>&1 | tee "$OUT/build.log"

echo "========== PORTABLE LINKING =========="

ninja -C "$BUILD" -t commands \
    sys/v4l2/libgstvideo4linux2.so \
    > "$OUT/ninja-commands.txt"

python3 <<'PY'
import os
import shlex
import shutil
import subprocess
from pathlib import Path

out = Path(os.environ["OUT"])
build = Path(os.environ["BUILD"])
artifact = Path(os.environ["ARTIFACT"])

built = build / "sys/v4l2/libgstvideo4linux2.so"
target = artifact / "libgstvideo4linux2.so"

def dynamic(path):
    return subprocess.check_output(
        ["readelf", "-d", str(path)],
        text=True
    )

def has_rpath(text):
    return "(RPATH)" in text or "(RUNPATH)" in text

args = shlex.split(
    (out / "ninja-commands.txt")
    .read_text().splitlines()[-1]
)

if (
    not args
    or "-shared" not in args
    or args.count("-o") != 1
):
    raise SystemExit("Unexpected linker command")

if any(
    token in ("&&", "||", ";", "|", ">", "<")
    for token in args
):
    raise SystemExit("Unsupported linker wrapper")

index = args.index("-o")

if (build / args[index + 1]).resolve() != built.resolve():
    raise SystemExit("Unexpected linker output")

args[index + 1] = str(target)

if has_rpath(dynamic(built)):

    clean = []
    removed = []

    for token in args:

        if token.startswith("-Wl,-rpath,"):
            value = token.split(",", 2)[2]

        elif token.startswith("-Wl,-rpath="):
            value = token.split("=", 1)[1]

        else:
            clean.append(token)
            continue

        if not value or "," in value:
            raise SystemExit("Unsupported RUNPATH option")

        removed.append(token)

    if not removed:
        raise SystemExit("Unrecognized RUNPATH option")

    # Preserve link-time dependency search paths.
    # These do not create an ELF RPATH or RUNPATH.
    allowed_link_time = (
        "-Wl,-rpath-link,",
        "-Wl,-rpath-link=",
        "-Wl,--rpath-link,",
        "-Wl,--rpath-link=",
    )

    for token in clean:

        if "-rpath" not in token:
            continue

        if token.startswith(allowed_link_time):
            print("Preserved link-time option:", token)
            continue

        raise SystemExit(
            f"Unexpected remaining RUNPATH option: {token}"
        )

    for token in removed:
        print("Removed runtime path:", token)

    subprocess.run(
        clean,
        cwd=build,
        check=True
    )

else:
    shutil.copy2(built, target)

if has_rpath(dynamic(target)):
    raise SystemExit("Portable linking failed")

print("[PASS] No RPATH or RUNPATH")
PY

echo "========== BINARY VERIFICATION =========="

PLUGIN="$ARTIFACT/libgstvideo4linux2.so"

readelf -h "$PLUGIN"
readelf -n "$PLUGIN"
readelf -A "$PLUGIN"

ldd -r "$PLUGIN" > "$OUT/dependencies.txt" 2>&1

if grep -Eiq \
    'not found|undefined symbol' \
    "$OUT/dependencies.txt"
then
    cat "$OUT/dependencies.txt"
    echo "[ERROR] Unresolved dependencies"
    exit 1
fi

(
    cd "$ARTIFACT"

    sha256sum libgstvideo4linux2.so > SHA256SUMS

    cat SHA256SUMS

    if sha256sum -c \
        "$ROOT/manifests/expected-plugin.sha256"
    then

        echo "[PASS] Reference binary checksum matched"

    else

        echo "[HOLD] Binary differs from reference release"
        echo "[INFO] Review compiler and dependency versions"

        exit 1

    fi
)

echo "Artifact: $PLUGIN"

echo "[PASS] Native RISC-V build"
echo "[PASS] Reference binary reproducibility"
