#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 GROTAXE
"""GROTAXE MVX user-space installation manager."""

import argparse
import fcntl
import hashlib
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

VERSION = "0.1.0"

SOURCE = Path(__file__).resolve().parent.parent

PLUGIN = "lib/gstreamer-1.0/libgstvideo4linux2.so"
CLI = "bin/grotaxe-mvx"

FILES = (
    "VERSION",
    "LICENSE",
    "AUTHORS",
    "COPYRIGHT",
    "LICENSE-MIT",
    "LICENSING.md",
    "install.sh",
    "uninstall.sh",
    CLI,
    PLUGIN,
    "scripts/manage-install.py",
)

EXPECTED = {
    PLUGIN:
        "417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40",
    CLI:
        "3bc58991966b778322c320f3fd0e7b481870a93c345686df48c688b6f384da6c",
}

ALL_FILES = set(FILES) | {"SHA256SUMS"}

ALL_DIRS = {
    str(parent)
    for name in ALL_FILES
    for parent in Path(name).parents
    if str(parent) != "."
}

LINK_TARGET = "../lib/grotaxe-mvx/bin/grotaxe-mvx"


def fail(message):
    raise RuntimeError(message)


def exists(path):
    return os.path.lexists(path)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify_tree(root):

    if root.is_symlink() or not root.is_dir():
        fail(f"Invalid package directory: {root}")

    files = set()
    directories = set()

    for current, dirs, names in os.walk(root, followlinks=False):

        current = Path(current)

        for name in dirs:

            path = current / name

            if path.is_symlink() or not path.is_dir():
                fail(f"Unexpected directory: {path}")

            directories.add(str(path.relative_to(root)))

        for name in names:

            path = current / name

            if path.is_symlink() or not path.is_file():
                fail(f"Unexpected file: {path}")

            files.add(str(path.relative_to(root)))

    if files != ALL_FILES or directories != ALL_DIRS:
        fail("Package file inventory mismatch")

    manifest = {}

    for line in (root / "SHA256SUMS").read_text().splitlines():

        match = re.fullmatch(r"([a-f0-9]{64})  (.+)", line)

        if not match:
            fail("Invalid checksum manifest")

        checksum, name = match.groups()

        if name not in FILES or name in manifest:
            fail(f"Unexpected manifest entry: {name}")

        manifest[name] = checksum

    if set(manifest) != set(FILES):
        fail("Incomplete checksum manifest")

    for name, checksum in EXPECTED.items():
        if manifest[name] != checksum:
            fail(f"Unexpected release identity: {name}")

    for name, checksum in manifest.items():

        if digest(root / name) != checksum:
            fail(f"Checksum mismatch: {name}")

    if (root / "VERSION").read_text().strip() != VERSION:
        fail("Package version mismatch")

    for name in (CLI, "install.sh", "uninstall.sh"):

        if not os.access(root / name, os.X_OK):
            fail(f"Executable permission missing: {name}")

    print("[PASS] Package integrity", flush=True)


def owned_directory(path):

    if path.is_symlink() or not path.is_dir():
        fail(f"Unsafe installation directory: {path}")

    info = path.stat()

    if info.st_uid != os.getuid():
        fail(f"Directory is not owned by current user: {path}")

    if info.st_mode & (stat.S_IWGRP | stat.S_IWOTH):
        fail(f"Directory writable by other users: {path}")


def check_platform():

    if platform.system() != "Linux":
        fail("Linux is required")

    if platform.machine() != "riscv64":
        fail("Unsupported architecture")

    tool = shutil.which("gst-inspect-1.0")

    if not tool:
        fail("GStreamer is not installed")

    output = subprocess.check_output(
        [tool, "--version"],
        text=True,
        env={**os.environ, "LC_ALL": "C"}
    )

    if not re.search(r"^GStreamer 1\.24\.2$", output, re.M):
        fail("GStreamer 1.24.2 is required")

    print("[PASS] Platform compatibility", flush=True)


def install(prefix, target, link):

    verify_tree(SOURCE)
    check_platform()

    if exists(target):
        fail("Package already installed or destination occupied")

    if exists(link):
        fail("CLI destination already occupied")

    temporary = Path(
        tempfile.mkdtemp(
            prefix=".grotaxe-mvx-install-",
            dir=target.parent
        )
    )

    published = False
    linked = False

    try:

        for name in sorted(ALL_FILES):

            destination = temporary / name

            destination.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            shutil.copy2(SOURCE / name, destination)

        verify_tree(temporary)

        if exists(target) or exists(link):
            fail("Installation destination became occupied")

        os.rename(temporary, target)
        published = True

        link.symlink_to(LINK_TARGET)
        linked = True

        verify_tree(target)

        if link.resolve() != (target / CLI).resolve():
            fail("Installed entry point mismatch")

    except BaseException:

        if linked and link.is_symlink():
            if os.readlink(link) == LINK_TARGET:
                link.unlink()

        if published:
            shutil.rmtree(target)
        elif temporary.exists():
            shutil.rmtree(temporary)

        raise

    print(f"[PASS] GROTAXE MVX {VERSION} installed")
    print(f"Package: {target}")
    print(f"Command: {link}")

    if str(link.parent) not in os.environ.get(
        "PATH", ""
    ).split(os.pathsep):

        print(
            "[INFO] CLI directory is not in PATH. "
            "Use the full command path."
        )

    print("[PASS] System configuration unchanged")


def uninstall(prefix, target, link):

    if not exists(target):
        fail("GROTAXE MVX is not installed")

    verify_tree(target)

    if not link.is_symlink():
        fail("Installed entry point is not the expected symlink")

    if os.readlink(link) != LINK_TARGET:
        fail("Installed entry point was modified")

    if link.resolve() != (target / CLI).resolve():
        fail("Installed entry point mismatch")

    # Remove only verified package files.
    # Do not recursively remove the installation prefix.

    link.unlink()

    for name in sorted(ALL_FILES):
        (target / name).unlink()

    for name in sorted(
        ALL_DIRS,
        key=lambda x: len(Path(x).parts),
        reverse=True
    ):
        (target / name).rmdir()

    target.rmdir()

    print(f"[PASS] GROTAXE MVX {VERSION} removed")
    print("[PASS] Unrelated files preserved")
    print("[INFO] User registry cache retained")
    print("[PASS] System configuration unchanged")


def main():

    parser = argparse.ArgumentParser(
        description="GROTAXE MVX installation manager"
    )

    parser.add_argument(
        "action",
        choices=("install", "uninstall")
    )

    parser.add_argument(
        "--prefix",
        type=Path,
        default=Path.home() / ".local",
        help="User-owned installation prefix"
    )

    args = parser.parse_args()

    if os.getuid() == 0:
        fail("Run without sudo")

    os.umask(0o022)

    prefix = args.prefix.expanduser()

    if not prefix.is_absolute():
        fail("Installation prefix must be absolute")

    if any(c.isspace() for c in str(prefix)) or ":" in str(prefix):
        fail("Installation prefix contains unsupported characters")

    if args.action == "install":

        # Validate source before creating destination directories.
        verify_tree(SOURCE)
        check_platform()

        if not prefix.exists():

            if prefix != Path.home() / ".local":
                fail("Custom installation prefix must already exist")

            prefix.mkdir(parents=True, mode=0o755)

    owned_directory(prefix)

    prefix = prefix.resolve(strict=True)

    if any(c.isspace() for c in str(prefix)) or ":" in str(prefix):
        fail("Resolved prefix contains unsupported characters")

    # Advisory lock for concurrent installer invocations.
    fd = os.open(
        prefix,
        os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    )

    try:

        fcntl.flock(
            fd,
            fcntl.LOCK_EX | fcntl.LOCK_NB
        )

        for directory in (prefix / "bin", prefix / "lib"):

            if args.action == "install" and not exists(directory):
                directory.mkdir(mode=0o755)

            owned_directory(directory)

        target = prefix / "lib/grotaxe-mvx"
        link = prefix / "bin/grotaxe-mvx"

        if args.action == "install":
            install(prefix, target, link)
        else:
            uninstall(prefix, target, link)

    finally:
        os.close(fd)


if __name__ == "__main__":

    try:
        main()
    except (RuntimeError, OSError, subprocess.SubprocessError) as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)
