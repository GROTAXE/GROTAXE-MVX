# GROTAXE MVX — Native Build and Reproducibility

**Source Reconstruction, RISC-V Compilation and Artifact Verification**

Version: 0.1.0
Developer: GROTAXE

---

## Contents

- [Build overview](#1-build-overview)
- [Source distribution](#2-source-distribution)
- [Reference toolchain](#3-reference-toolchain)
- [Build prerequisites](#4-build-prerequisites)
- [Dependency preparation](#5-dependency-preparation)
- [Source integrity](#6-source-integrity)
- [Source layout](#7-source-layout)
- [Compatibility patch series](#8-compatibility-patch-series)
- [Native build procedure](#9-native-build-procedure)
- [Build configuration](#10-build-configuration)
- [Parallel compilation](#11-parallel-compilation)
- [Native artifact](#12-native-artifact)
- [Dynamic linking](#13-dynamic-linking)
- [Binary reproducibility](#14-binary-reproducibility)
- [Build verification](#15-build-verification)
- [Runtime deployment](#16-runtime-deployment)
- [Build troubleshooting](#17-build-troubleshooting)
- [Reproducibility boundaries](#18-reproducibility-boundaries)
- [Licensing](#19-licensing)

---

## 1. Build Overview

GROTAXE MVX is built natively for Linux riscv64
using the GStreamer Video4Linux2 subsystem.

The implementation is based on the Ubuntu
GStreamer Good Plugins source package.

The native output is a modified GStreamer
shared-object plugin.

The project does not build a replacement
operating system, Linux kernel, hardware
driver or complete GStreamer runtime.

The build procedure reconstructs the
corresponding source and compiles the
required V4L2 plugin target.

The source build verifies the resulting
native artifact against the distributed
reference binary.

The validated build environment produces
a byte-identical native plugin.

## 2. Source Distribution

The corresponding source archive is:

    grotaxe-mvx-v0.1.0-source.tar.gz

The archive includes:

- Exact Ubuntu GStreamer source base.
- Six functional compatibility patches.
- Dated modification-notice patch.
- Ordered patch-series manifest.
- Native build script.
- Reference toolchain manifest.
- Native plugin SHA-256 reference.
- Original runtime script source.
- License and attribution materials.

The source base is:

| Property | Value |
|---|---|
| Ubuntu source package | gst-plugins-good1.0 |
| Source version | 1.24.2-1ubuntu1.10 |
| Upstream GStreamer version | 1.24.2 |

The supplied Ubuntu source tree is not
equivalent to an arbitrary upstream
GStreamer 1.24.2 checkout.

Distribution-specific modifications can
affect the resulting artifact.

The repository's source directory supports
code inspection.

For the supplied standalone build procedure,
use the complete corresponding source archive.

## 3. Reference Toolchain

| Component | Validated version |
|---|---|
| Architecture | riscv64 |
| ABI | LP64D |
| Operating system | Ubuntu 24.04.5 LTS |
| Kernel | 6.6.63-ky |
| GCC | 13.3.0 |
| GCC package revision | 13.3.0-6ubuntu2~24.04.1 |
| GNU ld | 2.42 |
| Meson | 1.3.2 |
| Ninja | 1.11.1 |
| pkg-config | 1.8.1 |
| GStreamer | 1.24.2 |
| GLib | 2.80.0 |
| libgudev | 238 |
| libv4l2 | 1.26.1 |

These are reference build-environment versions.

They are not independently established
minimum supported versions.

The complete toolchain manifest is available at:

[Toolchain manifest](../source/manifests/toolchain.txt)

## 4. Build Prerequisites

The native build requires:

- Linux riscv64 with LP64D ABI.
- GCC and GNU binutils.
- Meson.
- Ninja.
- Python 3.
- pkg-config.
- GNU patch.
- GNU tar and gzip.
- GNU Coreutils.
- Dynamic linker diagnostics.
- Debian package development utilities.
- Compatible GStreamer development headers.
- GLib development headers.
- libgudev development headers.
- libv4l development headers.
- Supporting development dependencies.

The build script is intended to execute
without root privileges.

The required development environment
must be prepared separately.

Neither the native compiler nor the
development SDK is bundled into the
binary distribution.

## 5. Dependency Preparation

The following Ubuntu package names
provide a reference starting point
for preparing a build environment.

| Package | Purpose |
|---|---|
| build-essential | Native compiler and build tools |
| binutils | Linking and ELF inspection |
| meson | Build configuration |
| ninja-build | Native build execution |
| python3 | Build orchestration |
| pkg-config | Development library discovery |
| patch | Patch application |
| tar | Source archive handling |
| gzip | Compressed source handling |
| coreutils | Checksums and filesystem operations |
| dpkg-dev | Debian source development tools |
| libgstreamer1.0-dev | GStreamer development headers |
| libgstreamer-plugins-base1.0-dev | Supporting multimedia development headers |
| libglib2.0-dev | GLib and GObject development headers |
| libgudev-1.0-dev | Device discovery development headers |
| libv4l-dev | Video4Linux development headers |

Additional dependencies may be needed
by the selected distribution configuration.

This table is not a complete independently
validated clean-system provisioning manifest.

Review the distribution package operations
before installing development dependencies.

For example, inspect a simulated operation:

```bash
apt-get -s install \
    build-essential \
    binutils \
    meson \
    ninja-build \
    python3 \
    pkg-config \
    patch \
    tar \
    gzip \
    dpkg-dev \
    libgstreamer1.0-dev \
    libgstreamer-plugins-base1.0-dev \
    libglib2.0-dev \
    libgudev-1.0-dev \
    libv4l-dev
```

This operation is a simulation.

The actual package installation remains
under the operator's control.

### Toolchain inspection

```bash
uname -m
gcc --version
ld --version
meson --version
ninja --version
pkg-config --version
```

### Development library inspection

```bash
for module in \
    gstreamer-1.0 \
    gstreamer-base-1.0 \
    gstreamer-video-1.0 \
    gstreamer-allocators-1.0 \
    glib-2.0 \
    gudev-1.0 \
    libv4l2
do
    printf '%s: ' "$module"
    pkg-config --modversion "$module" || break
done
```

A missing development dependency must be
resolved through the appropriate package
or development environment.

Do not bypass dependency checks using
arbitrary library substitutions.

## 6. Source Integrity

The source distribution SHA-256 is:

    781ff10d43090fdd0cf514b58a3a02fe30b64d417164b7e44e07fa4ded1bb39f

Verify the archive before extraction.

```bash
printf '%s  %s\n' \
    781ff10d43090fdd0cf514b58a3a02fe30b64d417164b7e44e07fa4ded1bb39f \
    grotaxe-mvx-v0.1.0-source.tar.gz |
    sha256sum -c -
```

A checksum mismatch requires investigation.

The source bundle also contains its
own file-integrity manifest.

After extraction, verify:

```bash
sha256sum -c SHA256SUMS
```

The archive and bundle integrity checks
are separate verification operations.

SHA-256 establishes content identity
against the expected digest.

It does not independently authenticate
the publisher.

See [Security](../SECURITY.md).

## 7. Source Layout

The principal corresponding source
bundle structure is:

```text
grotaxe-mvx-source/
├── VERSION
├── LICENSE
├── LICENSE-MIT
├── LICENSES/
├── LICENSING.md
├── AUTHORS
├── COPYRIGHT
├── BUILD.md
├── SHA256SUMS
├── build.sh
├── manifests/
│   ├── expected-plugin.sha256
│   └── toolchain.txt
├── patches/
│   ├── series
│   └── compatibility and notice patches
├── upstream/
│   └── gst-plugins-good-1.24.2.tar.gz
└── runtime-source/
```

The upstream archive contains the supplied
Ubuntu source tree.

The compatibility implementation is
represented as an ordered patch series.

The runtime tooling is supplied separately
from the GStreamer-derived code.

The complete bundle contains the
corresponding sources needed for the
supplied reconstruction procedure.

External development dependencies are
obtained separately.

## 8. Compatibility Patch Series

The patch order is defined in `patches/series`.

| Patch | Purpose |
|---|---|
| h264-compatibility.patch | MVX-specific H.264 decoder capability handling |
| capture-initialization.patch | Initial CAPTURE configuration |
| empty-buffer-handling.patch | Controlled empty-buffer recycling |
| format-epoch-management.patch | Format initialization state |
| session-lifecycle.patch | Hardware session closure and reopening |
| drain-flow-integrity.patch | Decoder drain and state integrity |
| modification-notices.patch | Dated source modification notices |

The first six patches implement the
functional compatibility mechanisms.

The final patch provides the associated
source modification notices.

The patches are applied in their
specified order.

Do not reorder, omit or independently
replace patches when reproducing the
distributed reference artifact.

A source modification creates a different
build input and may produce a different
native binary.

See [Architecture](ARCHITECTURE.md).

## 9. Native Build Procedure

Obtain the complete corresponding
source distribution and verify its
published checksum.

Inspect the archive:

```bash
tar -tzf grotaxe-mvx-v0.1.0-source.tar.gz
```

Extract into a new private working
directory:

```bash
EXTRACT=$(mktemp -d)

tar -xzf \
    grotaxe-mvx-v0.1.0-source.tar.gz \
    -C "$EXTRACT"

cd "$EXTRACT/grotaxe-mvx-source"
```

Verify the extracted bundle:

```bash
sha256sum -c SHA256SUMS
```

Review the build documentation and
toolchain manifest:

```bash
cat BUILD.md
cat manifests/toolchain.txt
cat patches/series
```

Execute the supplied build script:

```bash
./build.sh ../grotaxe-mvx-build
```

The output directory must not already
exist.

The build script reconstructs the
source tree in the selected output
workspace.

It does not replace the original
system GStreamer plugin.

It does not automatically install
system packages.

The expected native artifact is:

    ../grotaxe-mvx-build/artifacts/libgstvideo4linux2.so

## 10. Build Configuration

The supplied build script selects the
required GStreamer V4L2 plugin target.

The reference configuration uses:

| Configuration property | Reference setting |
|---|---|
| Build type | Release |
| Compilation architecture | Native riscv64 |
| V4L2 plugin | Enabled |
| V4L2 probing | Enabled |
| libgudev support | Enabled |
| libv4l2 support | Enabled |
| Automatic optional features | Disabled |
| Tests | Disabled in plugin compilation |
| Examples | Disabled |
| Documentation generation | Disabled |
| NLS | Disabled |
| ORC optimization in this build | Disabled |
| Dependency fallback downloads | Disabled |

The supplied script is the authoritative
implementation of the exact build
configuration.

Disabling unrelated optional features
keeps the native compilation targeted
at the required compatibility component.

The existing system GStreamer libraries
remain external dependencies.

Disabling ORC in this component build
does not imply that external libraries
cannot have their own ORC dependencies.

The compiler configuration includes
source-path normalization using
`-ffile-prefix-map`.

This reduces build-directory dependence
in generated binary content.

The build targets:

    sys/v4l2/libgstvideo4linux2.so

It does not require building and
installing every available GStreamer
plugin.

## 11. Parallel Compilation

The default build uses two parallel
Ninja jobs.

The supplied script supports the
`JOBS` environment variable.

For example:

```bash
JOBS=2 ./build.sh ../grotaxe-mvx-build
```

An alternative output directory
can be used for a separate rebuild:

```bash
JOBS=2 ./build.sh ../grotaxe-mvx-rebuild
```

Higher parallelism can increase
system resource consumption.

The appropriate job count depends
on available memory, processor
resources and system workload.

A higher job count does not establish
a faster runtime plugin.

The project does not automatically
change CPU frequency, memory settings
or operating-system configuration
during compilation.

## 12. Native Artifact

The distributed native component is:

    libgstvideo4linux2.so

Its reference characteristics are:

| Property | Value |
|---|---|
| File format | ELF64 shared object |
| Architecture | RISC-V |
| ABI | LP64D |
| Endianness | Little-endian |
| Compressed instruction support | RVC |
| Native artifact size | 384,920 bytes |
| Linking | Dynamic |
| Embedded RPATH | Absent |
| Embedded RUNPATH | Absent |

Reference SHA-256:

```text
417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40
```

Reference ELF Build ID:

```text
dc3ee1528fea9097e2034ea586ec9d74d4949618
```

The SHA-256 digest identifies the
reference binary content.

The Build ID provides an additional
native artifact identifier.

A Build ID is not a release signature.

The corresponding manifest is:

[Expected plugin checksum](../source/manifests/expected-plugin.sha256)

## 13. Dynamic Linking

GROTAXE MVX relies on external
system shared libraries.

The principal native dependency
families include:

- GStreamer.
- GStreamer Base and Video.
- GStreamer Allocators.
- GLib and GObject.
- libgudev.
- libv4l2.
- GNU libc.
- Supporting transitive libraries.

The build procedure checks whether
the resulting ELF contains embedded
runtime library search paths.

Where required by the supplied build
configuration, the linking command
is adjusted to remove embedded
RPATH or RUNPATH.

Link-time library search options
are distinct from runtime search
paths stored in the ELF.

The resulting artifact resolves
its external libraries through
the target system's dynamic
library configuration.

The native component is not a
fully static or self-contained
Linux executable.

See [Third-party Components](../THIRD_PARTY.md).

## 14. Binary Reproducibility

The reference build verifies
the generated native plugin against
its expected SHA-256 digest.

The supplied procedure reconstructs
the exact source base and applies
the ordered modifications.

Repeated native compilation within
the validated build environment
produces identical native plugin
bytes.

The reproducibility result applies
to the native shared-object artifact.

It does not imply identical archive
metadata, compression output or
binary generation on arbitrary
toolchains.

A different compiler revision,
development header set, linker or
distribution source configuration
can affect the resulting artifact.

The reference digest is part of
the build acceptance criteria.

A checksum mismatch requires
review before the result can
be described as a reproduction
of the distributed artifact.

## 15. Build Verification

Set the generated artifact path:

```bash
PLUGIN=../grotaxe-mvx-build/artifacts/libgstvideo4linux2.so
```

Inspect the native binary:

```bash
file "$PLUGIN"
readelf -h "$PLUGIN"
readelf -n "$PLUGIN"
readelf -A "$PLUGIN"
```

Inspect dynamic dependencies:

```bash
readelf -d "$PLUGIN"
ldd -r "$PLUGIN"
```

Run the dynamic linker diagnostics
only on trusted local build output.

Check for embedded runtime paths:

```bash
if readelf -d "$PLUGIN" |
    grep -E '\(RPATH\)|\(RUNPATH\)'
then
    echo "Unexpected embedded runtime search path"
else
    echo "No RPATH or RUNPATH found"
fi
```

The readelf command itself must
complete successfully for the
inspection result to be meaningful.

Verify the reference digest:

```bash
(
    cd ../grotaxe-mvx-build/artifacts

    printf '%s  %s\n' \
        417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40 \
        libgstvideo4linux2.so |
        sha256sum -c -
)
```

For two independently generated
local artifacts, direct binary
comparison is also possible:

```bash
cmp \
    ../grotaxe-mvx-build/artifacts/libgstvideo4linux2.so \
    ../grotaxe-mvx-rebuild/artifacts/libgstvideo4linux2.so
```

Native artifact equality and
successful dependency inspection
are separate from hardware
functional acceptance.

## 16. Runtime Deployment

Building the native plugin does
not automatically install it.

The official binary distribution
contains the runtime, installation
manager and corresponding licensing
materials.

For normal product use, follow
[Installation](INSTALLATION.md).

A rebuilt plugin matching the
reference digest establishes
native artifact reproduction.

A modified plugin with a different
digest is not the unchanged
v0.1.0 runtime artifact.

The official CLI and installer
use the expected binary identity
for integrity verification.

Development of modified runtime
packages requires consistent
integrity metadata and independent
validation.

Do not replace the verified plugin
inside an installed release package
without an appropriate development
and packaging procedure.

## 17. Build Troubleshooting

| Symptom | Initial investigation |
|---|---|
| Unsupported architecture | Inspect native architecture and ABI |
| Missing compiler | Verify the native toolchain |
| Missing development library | Inspect pkg-config resolution |
| Source checksum mismatch | Verify the corresponding source bundle |
| Patch application failure | Check the exact source base and patch order |
| Meson configuration failure | Inspect configuration diagnostics |
| Ninja compilation failure | Inspect the first compiler or linker error |
| Missing shared library | Inspect resolved native dependencies |
| Embedded runtime search path | Inspect final ELF dynamic entries |
| Native checksum mismatch | Compare toolchain, dependencies and build inputs |

Do not treat every differing binary
digest as evidence of a functional
decoder defect.

However, a differing digest is
not an accepted bit-exact reference
reproduction.

Preserve build diagnostics locally
and remove private filesystem or
environment details before sharing
them publicly.

## 18. Reproducibility Boundaries

The project establishes bit-exact
native binary reproduction within
the validated RISC-V environment.

The release does not claim:

- Identical builds on every Linux distribution.
- Identical builds using arbitrary compiler versions.
- Validated ARM or x86 native builds.
- Validated cross-compilation.
- A bundled complete development SDK.
- Independently certified reproducible builds.
- Bit-identical compressed archives across all environments.

The supplied source bundle and
toolchain information support
independent build investigation.

Any differences should be recorded
with the actual build environment
and resulting artifact digest.

## 19. Licensing

The corresponding source archive includes additional
complete GPL 2.0, LGPL 2.0 and LGPL 2.1 reference
license texts in its LICENSES directory.

These supplementary materials preserve the original
source licensing conditions and do not alter the
native compilation inputs or plugin identity.


Original GROTAXE build tooling
is licensed under the MIT License.

The modified GStreamer component
and its compatibility modifications
retain the applicable original
LGPL terms.

Original source attribution and
license notices must be preserved
when redistributing the corresponding
source or modified binaries.

See [Licensing](../LICENSING.md).

---

## Related Documentation

- [Architecture](ARCHITECTURE.md)
- [Hardware](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Installation](INSTALLATION.md)
- [Validation](VALIDATION.md)
- [Security](../SECURITY.md)
- [Licensing](../LICENSING.md)
- [Third-party Components](../THIRD_PARTY.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
