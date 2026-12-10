# GROTAXE MVX — Installation Guide

**Binary Distribution, Runtime Requirements and User-Space Deployment**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Installation overview](#1-installation-overview)
- [Supported environment](#2-supported-environment)
- [System dependencies](#3-system-dependencies)
- [Hardware prerequisites](#4-hardware-prerequisites)
- [Release downloads](#5-release-downloads)
- [Distribution integrity](#6-distribution-integrity)
- [Archive extraction](#7-archive-extraction)
- [Installation prefix](#8-installation-prefix)
- [Standard installation](#9-standard-installation)
- [Dedicated installation](#10-dedicated-installation)
- [Command availability](#11-command-availability)
- [Post-installation verification](#12-post-installation-verification)
- [Functional acceptance](#13-functional-acceptance)
- [Installed files](#14-installed-files)
- [Installation protection](#15-installation-protection)
- [Uninstallation](#16-uninstallation)
- [Reinstallation and upgrades](#17-reinstallation-and-upgrades)
- [Source distribution](#18-source-distribution)
- [Installation checklist](#19-installation-checklist)

---

## 1. Installation Overview

GROTAXE MVX is distributed as a native Linux
riscv64 software package.

The binary distribution contains the modified
GStreamer V4L2 plugin, command-line interface,
installation manager and corresponding
licensing materials.

The product is designed for non-invasive
user-space deployment.

The installer does not:

- Replace the original system GStreamer plugin.
- Install a new Linux kernel.
- Modify kernel modules.
- Replace device firmware.
- Change CPU frequency policies.
- Modify system memory configuration.
- Change device access permissions.
- Modify shell startup files.
- Install additional system packages automatically.

The runtime uses explicitly configured
process-local plugin selection.

Applications outside that environment retain
access to the original system multimedia
configuration.

Installation of GROTAXE MVX does not
independently enable missing hardware
or kernel functionality.

The target system must satisfy the required
platform and runtime prerequisites.

## 2. Supported Environment

The validated reference environment is:

| Component | Configuration |
|---|---|
| Hardware platform | Orange Pi RV2 |
| SoC | Ky X1 |
| Memory | 8 GB LPDDR4X |
| Operating system | Ubuntu 24.04.5 LTS |
| Architecture | riscv64 |
| Kernel | 6.6.63-ky |
| C library | GNU libc 2.39 |
| ABI | LP64D |
| GStreamer | 1.24.2 |
| Hardware decoder | Linlon MVX |
| Device | /dev/video0 |
| Codec | H.264 |
| Decoded output | NV12 |
| Validated memory mode | MMAP |

Other platforms and software environments
require separate compatibility evaluation.

The binary distribution is not intended
for direct use on ARM or x86 systems.

Check the platform before installation:

```bash
uname -s
uname -m
uname -r

cat /etc/os-release

gst-inspect-1.0 --version
```

The reference architecture is:

```text
Linux
riscv64
```

The validated GStreamer version is 1.24.2.

The installer checks platform compatibility,
but its acceptance does not constitute a
complete hardware compatibility test.

See [Compatibility](COMPATIBILITY.md)
for the validated release scope.

## 3. System Dependencies

GROTAXE MVX relies on existing system
libraries and multimedia components.

It does not bundle an independent
GStreamer runtime.

### 3.1 Runtime environment

The following tools and components are
used by the distribution:

- Bash.
- Python 3 standard library.
- GStreamer command-line utilities.
- GNU Coreutils and related system utilities.
- Standard Linux device interfaces.
- Dynamic linker and shared libraries.
- Compatible GStreamer media elements.

The Python installation manager does not
require additional pip-installed modules.

### 3.2 Principal native dependencies

| Component | Reference version |
|---|---|
| GStreamer Core | 1.24.2 |
| GStreamer Base | 1.24.2 |
| GStreamer Video | 1.24.2 |
| GStreamer Allocators | 1.24.2 |
| GLib / GObject | 2.80.0 |
| libgudev | 238 |
| libv4l2 | 1.26.1 |
| GNU libc | 2.39 |

These versions describe the validated
software environment.

They are not independently established
minimum versions.

The complete dependency inventory is
described in
[Third-party Components](../THIRD_PARTY.md).

### 3.3 Ubuntu package candidates

On Ubuntu 24.04, the required software
is normally supplied through distribution
packages.

The following package names provide a
reference for dependency preparation.

| Package | Purpose |
|---|---|
| bash | Runtime shell |
| python3 | Installation manager |
| coreutils | Checksums and file operations |
| tar | Archive extraction |
| gzip | Compressed archive handling |
| file | Native binary identification |
| binutils | ELF diagnostics |
| gstreamer1.0-tools | GStreamer CLI tools |
| gstreamer1.0-plugins-base | Basic media processing |
| gstreamer1.0-plugins-good | Standard multimedia elements |
| gstreamer1.0-plugins-bad | H.264 parsing and other media elements |
| libgstreamer1.0-0 | GStreamer core library |
| libgstreamer-plugins-base1.0-0 | Video and allocator libraries |
| libglib2.0-0t64 | GLib and GObject |
| libgudev-1.0-0 | Device discovery |
| libv4l-0t64 | Video4Linux library |
| gstreamer1.0-libav | Software-reference decoding |
| v4l-utils | Optional V4L2 diagnostics |
| ffmpeg | Optional synthetic test-stream generation |

Not all packages are required for every
application.

For example, the software-reference
decoder is used for comparison tests
rather than the hardware decoding path.

This list is a dependency preparation
reference, not a fully validated clean-OS
provisioning script.

Inspect the available package versions:

```bash
apt-cache policy \
    gstreamer1.0-tools \
    gstreamer1.0-plugins-base \
    gstreamer1.0-plugins-good \
    gstreamer1.0-plugins-bad \
    libgstreamer1.0-0 \
    libgstreamer-plugins-base1.0-0 \
    libgudev-1.0-0 \
    libv4l-0t64
```

When components are missing, install
the appropriate distribution packages
using the system package manager.

Review proposed package operations before
applying them.

For example, a simulated installation
can be inspected with:

```bash
apt-get -s install \
    gstreamer1.0-tools \
    gstreamer1.0-plugins-base \
    gstreamer1.0-plugins-good \
    gstreamer1.0-plugins-bad \
    gstreamer1.0-libav
```

Do not blindly downgrade or replace
system libraries to satisfy a version
check.

The package manager operation is separate
from GROTAXE MVX installation.

### 3.4 GStreamer element verification

Before attempting hardware decoding,
verify the required standard elements:

```bash
for element in filesrc h264parse fakesink fdsink; do
    gst-inspect-1.0 "$element" >/dev/null || break
    printf 'Available: %s\n' "$element"
done
```

For reference-output generation, also
verify:

```bash
gst-inspect-1.0 avdec_h264
gst-inspect-1.0 videoconvert
gst-inspect-1.0 filesink
```

The standard system plugin does not
need to register the MVX hardware
decoder successfully.

Resolving that compatibility issue
is the purpose of GROTAXE MVX.

## 4. Hardware Prerequisites

The reference hardware decoding
device is:

```text
/dev/video0
```

The corresponding driver identifier
is `mvx`.

Inspect the device:

```bash
ls -l /dev/video0

cat /sys/class/video4linux/video0/name

id
```

The executing user must have the
required access to the hardware
device.

Basic permission checks:

```bash
test -c /dev/video0 && echo "Character device available"

test -r /dev/video0 && echo "Read access available"

test -w /dev/video0 && echo "Write access available"
```

These checks do not prove that every
required driver operation will succeed.

The existing kernel must provide
the compatible V4L2 interface,
hardware firmware and memory-management
infrastructure.

The reference H.264 firmware path is:

```text
/lib/firmware/linlon-v52_v76-80-2/h264dec.fwb
```

GROTAXE MVX does not include this
firmware in its distribution.

The required firmware must be
provided by the target platform.

Inspect available memory:

```bash
grep -E '^(MemAvailable|CmaTotal|CmaFree):' \
    /proc/meminfo
```

The reference hardware configuration
provides 384 MiB of configured CMA.

This value is a reference environment
characteristic, not a universal
minimum requirement.

The CLI self-test requires sufficient
available CMA memory and acceptable
thermal conditions.

Do not change device permissions,
kernel parameters or firmware solely
because a preliminary check fails.

See [Troubleshooting](TROUBLESHOOTING.md).

## 5. Release Downloads

The GROTAXE MVX v0.1.0 release
provides the following files.

| File | Purpose | Approximate size |
|---|---|---:|
| grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz | Binary distribution | 192 KiB |
| grotaxe-mvx-v0.1.0-source.tar.gz | Corresponding source distribution | 8 MiB |
| SHA256SUMS | Release integrity manifest | Small text file |

Obtain the files from the project's
GitHub release distribution.

For normal installation, download
the binary archive and SHA256SUMS.

The source archive is required for
source inspection and native
recompilation, but not for running
the distributed binary.

Use a separate user-owned directory
for the downloaded files.

Do not execute installation scripts
from an unverified archive.

## 6. Distribution Integrity

The v0.1.0 binary distribution
has the following SHA-256 digest:

```text
7525828a9d7f7940d3b096ad242f3132576342b15f369dda6470c8b0da98cd56
```

The corresponding source distribution
has the following SHA-256 digest:

```text
781ff10d43090fdd0cf514b58a3a02fe30b64d417164b7e44e07fa4ded1bb39f
```

### 6.1 Verify the complete download set

When both archives are present
in the current directory:

```bash
sha256sum -c SHA256SUMS
```

Both archive checks must report OK.

### 6.2 Verify the binary archive alone

When only the binary archive
has been downloaded:

```bash
printf '%s  %s\n' \
    7525828a9d7f7940d3b096ad242f3132576342b15f369dda6470c8b0da98cd56 \
    grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz |
    sha256sum -c -
```

Expected output:

```text
grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz: OK
```

If the checksum differs, stop.

Download the archive again from
the trusted release distribution.

SHA-256 verifies content integrity.

It does not independently authenticate
the publisher or provide a digital
release signature.

See [Security](../SECURITY.md).

## 7. Archive Extraction

Inspect the verified archive:

```bash
tar -tzf grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz
```

Extract it into a new private
temporary directory:

```bash
EXTRACT=$(mktemp -d)

tar -xzf \
    grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz \
    -C "$EXTRACT"

cd "$EXTRACT/grotaxe-mvx"
```

Verify the extracted package:

```bash
sha256sum -c SHA256SUMS
```

All listed files must match.

The extracted package contains
the installation and uninstallation
entry points:

```text
install.sh
uninstall.sh
```

Do not modify the extracted files
before installation.

The installation manager verifies
the expected package contents and
integrity manifest.

## 8. Installation Prefix

GROTAXE MVX uses a user-owned
installation prefix.

The default prefix is:

```text
$HOME/.local
```

The installer also supports
an explicitly selected prefix:

```bash
./install.sh --prefix "$PREFIX"
```

The custom prefix must be an
existing suitable directory.

The installation manager checks
ownership and directory permissions.

Group-writable and world-writable
destination directories are not
accepted.

The prefix should be an absolute
path without whitespace or colon
characters.

Existing symbolic links or unsafe
destination structures can prevent
installation.

The product does not automatically
change unrelated directories to
satisfy its installation policy.

### Inspect a proposed prefix

```bash
stat -c '%A %a %U:%G %n' "$PREFIX"
```

A private directory with mode
0700 is an appropriate choice
for a dedicated installation.

## 9. Standard Installation

The default installation is
appropriate when the user's
standard local prefix satisfies
the required ownership and
permission checks.

If the directory does not exist,
create it as the executing user:

```bash
if [ ! -e "$HOME/.local" ] &&
   [ ! -L "$HOME/.local" ]; then
    mkdir -m 700 "$HOME/.local"
fi
```

From the verified extracted package:

```bash
./install.sh
```

The default command location is:

```text
$HOME/.local/bin/grotaxe-mvx
```

Verify the installation:

```bash
"$HOME/.local/bin/grotaxe-mvx" --version
"$HOME/.local/bin/grotaxe-mvx" verify
```

The default prefix must not be
assumed to be compatible on every
system.

If its existing permissions do
not satisfy the installer, use
a dedicated protected prefix
instead of modifying unrelated
user directories.

Do not use sudo to run the
GROTAXE MVX installer.

## 10. Dedicated Installation

A dedicated prefix provides a
clear separation from other
user-installed software.

For example:

```bash
PREFIX="$HOME/.grotaxe-mvx"

if [ ! -e "$PREFIX" ] &&
   [ ! -L "$PREFIX" ]; then
    mkdir -m 700 "$PREFIX"
fi

stat -c '%A %a %U:%G %n' "$PREFIX"
```

Install the verified package:

```bash
./install.sh --prefix "$PREFIX"
```

Set the command path:

```bash
MVX="$PREFIX/bin/grotaxe-mvx"
```

Verify:

```bash
"$MVX" --version
"$MVX" verify
"$MVX" check
```

Expected product version:

```text
GROTAXE MVX 0.1.0
```

A successful installation does
not require a reboot.

The installer does not replace
any system GStreamer library.

The dedicated prefix remains
independent of the original
system plugin directory.

## 11. Command Availability

The installer creates a command
entry in the selected prefix's
`bin` directory.

It does not automatically change
the user's PATH.

The CLI can always be invoked
using its full installed path:

```bash
"$HOME/.grotaxe-mvx/bin/grotaxe-mvx" check
```

For the current shell session,
the selected command directory
can optionally be added to PATH:

```bash
export PATH="$HOME/.grotaxe-mvx/bin:$PATH"

command -v grotaxe-mvx
```

This does not globally replace
GStreamer.

It only makes the GROTAXE MVX
command available by name.

Persistent shell configuration
changes are optional and remain
under user control.

## 12. Post-Installation Verification

The following sequence checks
the installed runtime.

### Product version

```bash
"$MVX" --version
```

### Native component information

```bash
"$MVX" --build-info
```

### Plugin integrity

```bash
"$MVX" verify
```

### Runtime compatibility

```bash
"$MVX" check
```

### Detailed diagnostics

```bash
"$MVX" doctor
```

### Decoder inspection

```bash
"$MVX" inspect
```

The compatibility check should
confirm:

- Native Linux riscv64 execution.
- GStreamer 1.24.2.
- Device access.
- Native plugin integrity.
- Hardware decoder registration.
- Process-local plugin selection.

The inspection output identifies
the selected native plugin.

Its filename should point to the
GROTAXE MVX installation rather
than the original system plugin.

A successful check confirms the
runtime configuration.

Actual decoding correctness must
be established using a functional
test.

## 13. Functional Acceptance

Use a known H.264 elementary
stream and its matching NV12
reference file:

```bash
"$MVX" self-test sample.h264 reference.nv12
```

Both input files must be available
and readable.

The reference must contain the
decoded NV12 frames corresponding
to exactly the same encoded input.

Successful output includes a
byte-exact NV12 comparison result.

The self-test is a bounded
validation operation.

It is not designed for arbitrarily
long video files.

The command does not download
reference media automatically.

Test-stream generation and
software-reference preparation
are described in [Usage](USAGE.md).

For initial deployment, use a short
synthetic test stream.

Ensure that the hardware decoder
is not occupied by another
application.

## 14. Installed Files

A typical installation has the
following structure:

```text
PREFIX/
├── bin/
│   └── grotaxe-mvx
└── lib/
    └── grotaxe-mvx/
        ├── VERSION
        ├── LICENSE
        ├── LICENSE-MIT
        ├── LICENSING.md
        ├── AUTHORS
        ├── COPYRIGHT
        ├── SHA256SUMS
        ├── install.sh
        ├── uninstall.sh
        ├── bin/
        │   └── grotaxe-mvx
        ├── lib/
        │   └── gstreamer-1.0/
        │       └── libgstvideo4linux2.so
        └── scripts/
            └── manage-install.py
```

The command entry is a symbolic
link to the installed CLI.

The native plugin is stored
inside the dedicated package
directory.

The private GStreamer registry
is maintained separately in
the user's cache location.

The default cache base follows
`XDG_CACHE_HOME` when configured,
or the user's standard cache
directory otherwise.

The approximate packaged runtime
disk usage is 532 KiB on the
reference filesystem.

System dependencies and generated
cache files are not included
in this size.

## 15. Installation Protection

The installation manager checks:

- Supported platform.
- Package inventory.
- File integrity.
- Installation directory ownership.
- Installation directory permissions.
- Existing destination conflicts.
- Expected command entry structure.

The installer refuses duplicate
installation into an occupied
package destination.

It does not silently overwrite
an existing GROTAXE MVX installation.

The validation campaign also
confirms rejection of a package
containing a modified license file.

This demonstrates that the
integrity manifest covers the
licensing materials as well
as executable components.

The checks are intended to prevent
accidental installation of an
incorrect or modified package.

They do not constitute a complete
security sandbox or protection
against all malicious local
filesystem activity.

## 16. Uninstallation

Stop applications launched through
GROTAXE MVX before removing
the runtime.

Use the uninstaller from the
verified binary distribution.

### Remove the default installation

From the verified extracted package:

```bash
./uninstall.sh
```

### Remove a dedicated installation

```bash
PREFIX="$HOME/.grotaxe-mvx"

./uninstall.sh --prefix "$PREFIX"
```

The uninstaller verifies the
installed package before removal.

It removes the expected package
directory and command entry.

It does not intentionally remove
unrelated files from the prefix.

The prefix and its parent
directories can remain present.

User registry cache files are
retained.

This is intentional.

The uninstaller does not remove
GStreamer, system libraries,
kernel drivers or firmware.

### Verify removal

```bash
test ! -e "$PREFIX/lib/grotaxe-mvx" &&
    echo "Package removed"

test ! -e "$PREFIX/bin/grotaxe-mvx" &&
test ! -L "$PREFIX/bin/grotaxe-mvx" &&
    echo "Command removed"
```

If removal is refused because
installed files have been modified,
do not bypass the integrity checks
without investigating the reason.

See [Troubleshooting](TROUBLESHOOTING.md).

## 17. Reinstallation and Upgrades

GROTAXE MVX v0.1.0 does not
provide an automatic in-place
upgrade mechanism.

For reinstallation:

1. Stop applications using the runtime.
2. Verify the existing installation.
3. Preserve any user-generated data.
4. Uninstall the existing package.
5. Verify the replacement archive.
6. Install the replacement package.
7. Run compatibility checks.
8. Perform functional acceptance.

The runtime installation directory
should not be used to store
application data or custom media.

Keep user-generated files outside
the package directory.

Do not manually replace the native
plugin inside an accepted installation.

The reference binary digest is
part of the runtime integrity model.

## 18. Source Distribution

The corresponding source distribution
contains:

- Exact Ubuntu GStreamer source base.
- Ordered compatibility patches.
- Dated modification notices.
- Native build system.
- Toolchain manifest.
- Reference binary checksum.
- Runtime script source code.
- Original licenses and attribution.

Source compilation is not required
for normal binary installation.

For native compilation, use the
complete corresponding source archive.

The repository's source inspection
directory alone is not a complete
build bundle.

See [Build](BUILD.md) for the
native compilation procedure.

## 19. Installation Checklist

- [ ] Confirm native Linux riscv64.
- [ ] Verify GStreamer 1.24.2.
- [ ] Identify the compatible MVX device.
- [ ] Confirm hardware access permissions.
- [ ] Verify the release archive checksum.
- [ ] Extract the archive into a new directory.
- [ ] Verify all packaged file checksums.
- [ ] Select a suitable user-owned prefix.
- [ ] Install without root privileges.
- [ ] Verify the installed plugin.
- [ ] Run the compatibility check.
- [ ] Inspect the selected decoder.
- [ ] Perform a short functional self-test.
- [ ] Validate the intended application workload.

---

## Related Documentation

- [Hardware](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Usage](USAGE.md)
- [Troubleshooting](TROUBLESHOOTING.md)
- [Build](BUILD.md)
- [Limitations](LIMITATIONS.md)
- [Licensing](../LICENSING.md)
- [Security](../SECURITY.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
