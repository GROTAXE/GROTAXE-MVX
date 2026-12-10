# GROTAXE MVX — Third-party Components

**External Dependencies, Attribution and License Information**

Version: 0.1.0
Developer: GROTAXE

---

## Contents

- [Overview](#1-overview)
- [Bundled source components](#2-bundled-source-components)
- [External dependency inventory](#3-external-dependency-inventory)
- [Package license overview](#4-package-license-overview)
- [Dependency relationships](#5-dependency-relationships)
- [Non-runtime components](#6-non-runtime-components)
- [Hardware components](#7-hardware-components)
- [Verification procedures](#8-verification-procedures)
- [Redistribution considerations](#9-redistribution-considerations)
- [Inventory limitations](#10-inventory-limitations)

---

## 1. Overview

GROTAXE MVX relies on a combination of
GStreamer-derived code and existing
system components.

The binary distribution contains the
modified GStreamer V4L2 plugin and
original project runtime tooling.

External operating-system shared
libraries are not bundled in the
binary distribution.

The reference native dependency
inventory identifies 21 unique
distribution packages providing
27 resolved shared-library and
dynamic-loader objects.

The inventory includes direct and
transitive dynamic dependencies.

These numbers describe the inspected
native plugin dependency closure,
not every possible GStreamer application
or multimedia pipeline dependency.

## 2. Bundled Source Components

The corresponding source distribution
contains the Ubuntu GStreamer Good
Plugins source base:

    gst-plugins-good1.0
    1.24.2-1ubuntu1.10

The GStreamer-derived compatibility
implementation retains its applicable
original LGPL licensing terms.

The original Ubuntu source package
also contains files with other
licensing conditions.

The preserved package copyright
record includes LGPL, GPL, BSD
and MIT/X11-related declarations.

The terms applicable to a particular
file are determined by its actual
copyright and license notices.

The source package license inventory
must not be interpreted as a single
license expression for every file.

Original attribution is available in:

- [AUTHORS](third-party/gstreamer/AUTHORS)
- [COPYRIGHT](third-party/gstreamer/COPYRIGHT)
- [COPYING](third-party/gstreamer/COPYING)

## 3. External Dependency Inventory

The following table identifies the
installed packages and library objects
observed in the validated Linux riscv64
reference environment.

The versions are observed Ubuntu
package revisions, not universal
minimum version requirements.

All listed packages were identified
for the riscv64 architecture.

| Package | Observed version | Resolved library objects |
|---|---|---|

| `libc6` | `2.39-0ubuntu8.13` | `ld-linux-riscv64-lp64d.so.1`, `libc.so.6`, `libm.so.6` |
| `libbz2-1.0` | `1.0.8-5.1ubuntu0.1` | `libbz2.so.1.0` |
| `libcap2` | `1:2.66-5ubuntu2.4` | `libcap.so.2` |
| `libdrm2` | `2.4.125-1ubuntu0.1~24.04.2` | `libdrm.so.2` |
| `libdw1t64` | `0.190-1.1ubuntu0.2` | `libdw.so.1` |
| `libelf1t64` | `0.190-1.1ubuntu0.2` | `libelf.so.1` |
| `libffi8` | `3.4.6-1build1` | `libffi.so.8` |
| `libglib2.0-0t64` | `2.80.0-6ubuntu3.10` | `libglib-2.0.so.0`, `libgmodule-2.0.so.0`, `libgobject-2.0.so.0` |
| `libgstreamer-plugins-base1.0-0` | `1.24.2-1ubuntu0.8` | `libgstallocators-1.0.so.0`, `libgstvideo-1.0.so.0` |
| `libgstreamer1.0-0` | `1.24.2-1ubuntu0.2` | `libgstbase-1.0.so.0`, `libgstreamer-1.0.so.0` |
| `libgudev-1.0-0` | `1:238-5ubuntu1` | `libgudev-1.0.so.0` |
| `libjpeg-turbo8` | `2.1.5-2ubuntu2` | `libjpeg.so.8` |
| `liblzma5` | `5.6.1+really5.4.5-1ubuntu0.4` | `liblzma.so.5` |
| `liborc-0.4-0t64` | `1:0.4.38-1ubuntu0.1` | `liborc-0.4.so.0` |
| `libpcre2-8-0` | `10.42-4ubuntu2.2` | `libpcre2-8.so.0` |
| `libudev1` | `255.4-1ubuntu8.19` | `libudev.so.1` |
| `libunwind8` | `1.6.2-3build1.1` | `libunwind.so.8` |
| `libv4l-0t64` | `1.26.1-4build3` | `libv4l2.so.0` |
| `libv4lconvert0t64` | `1.26.1-4build3` | `libv4lconvert.so.0` |
| `zlib1g` | `1:1.3.dfsg-3.1ubuntu2.3` | `libz.so.1` |
| `libzstd1` | `1.5.5+dfsg2-2ubuntu0.1` | `libzstd.so.1` |

The inventory identifies each resolved
library object with its corresponding
distribution package.

The dynamic loader is accounted for
through the GNU C Library package.

Multiple shared libraries can belong
to the same distribution package.

The package and library counts
therefore describe different properties.

## 4. Package License Overview

The following descriptions summarize
the principal license families and
additional notices identified for the
dependency packages.

They are not complete SPDX license
expressions for all files within
those packages.

The full package copyright records
remain authoritative for file-level
license and attribution information.

| Package | Component | License overview |
|---|---|---|

| `libc6` | GNU C Library and dynamic loader | LGPL 2.1 or later for the principal library; additional component-specific terms |
| `libbz2-1.0` | bzip2 decompression library | BSD variant; GPL-2 notices also present |
| `libcap2` | Linux capabilities library | BSD-3-Clause and GPL-2 family terms |
| `libdrm2` | Direct Rendering Manager library | Primarily MIT; consult package notices |
| `libdw1t64` | elfutils DWARF library | LGPL, GPL, BSD and additional file-specific terms |
| `libelf1t64` | elfutils ELF library | LGPL, GPL, BSD and additional file-specific terms |
| `libffi8` | Foreign function interface | Expat/MIT, X11 and additional file-specific terms |
| `libglib2.0-0t64` | GLib, GObject and GModule | LGPL family and additional file-specific terms |
| `libgstreamer-plugins-base1.0-0` | GStreamer base plugin libraries | LGPL family, BSD, GPL and additional notices |
| `libgstreamer1.0-0` | GStreamer core and base libraries | LGPL family; GPL notices also present |
| `libgudev-1.0-0` | GObject device discovery interface | LGPL-2-or-later |
| `libjpeg-turbo8` | JPEG processing library | BSD, Expat/MIT, NTP, zlib and additional terms |
| `liblzma5` | XZ/LZMA compression library | Public-domain, LGPL, GPL and file-specific terms |
| `liborc-0.4-0t64` | Optimized Inner Loop Runtime Compiler | BSD-2-Clause and BSD-3-Clause upstream licensing |
| `libpcre2-8-0` | PCRE2 regular expression library | BSD family, X11 and public-domain notices |
| `libudev1` | Linux device discovery library | LGPL, GPL, Expat/MIT and additional terms |
| `libunwind8` | Stack unwinding library | Expat/MIT; GPL-2-or-later notices also present |
| `libv4l-0t64` | Video4Linux userspace library | LGPL, GPL, BSD and additional file-specific terms |
| `libv4lconvert0t64` | Video4Linux format conversion library | LGPL, GPL, BSD and additional file-specific terms |
| `zlib1g` | zlib compression library | Zlib |
| `libzstd1` | Zstandard compression library | BSD, GPL, Expat/MIT and zlib notices |

### Package copyright records

Ubuntu package copyright information
can normally be inspected at:

    /usr/share/doc/PACKAGE/copyright

Replace PACKAGE with the relevant
distribution package name.

The copyright file may contain
multiple file-specific licensing
sections and attribution notices.

The referenced versions correspond
to the validated dependency inventory.

### GNU libc

The principal GNU C Library is
distributed under applicable LGPL
terms, with additional component-specific
licensing information.

The package copyright record must
be consulted for the full details.

Upstream licensing reference:

https://sourceware.org/glibc/manual/2.31/html_node/Copying.html

This upstream documentation reference
does not replace the copyright record
for the actual installed package.

### libdrm

The external libdrm dependency
provides Direct Rendering Manager
userspace functionality.

Its upstream licensing is primarily
MIT, subject to the corresponding
component notices.

The presence of libdrm in the
dependency inventory does not establish
GPU-accelerated decoding or rendering
as a validated GROTAXE MVX feature.

### ORC

ORC provides optimized computational
loop functionality used by external
multimedia libraries.

The upstream project uses BSD-2-Clause
and BSD-3-Clause licensing.

Upstream documentation:

https://gstreamer.pages.freedesktop.org/orc/docs/latest/

ORC remains present in the inspected
external dependency closure.

This is compatible with disabling
ORC optimization in the targeted
GROTAXE MVX component build.

An external library can retain
its own ORC dependency.

The project does not claim custom
ORC or RISC-V vector optimization
as its primary acceleration mechanism.

### Unstructured copyright records

The reference GNU libc, libdrm
and ORC package copyright records
do not use the same machine-readable
License field structure as the
other inspected records.

Their entries above describe general
upstream licensing.

The original distribution package
records must be read for the
complete revision-specific terms.

## 5. Dependency Relationships

The native compatibility plugin
uses the existing GStreamer and
Linux userspace environment.

```mermaid
flowchart TD
    A["GROTAXE MVX native plugin"]
    B["GStreamer libraries"]
    C["GLib and GObject"]
    D["Device discovery libraries"]
    E["Video4Linux libraries"]
    F["Other system libraries"]
    G["GNU libc and dynamic loader"]
    H["Linux V4L2 driver"]
    I["Hardware decoder"]

    A --> B
    A --> C
    A --> D
    A --> E
    A --> G
    B --> F
    C --> F
    D --> F
    E --> F
    A --> H
    H --> I
```

This is a conceptual dependency
architecture rather than an exact
DT_NEEDED graph.

The complete library inventory
includes dependencies reached
indirectly through other libraries.

The presence of a library does
not independently establish use
of every feature provided by
that library.

For example, a JPEG-related library
in the native dependency closure
does not establish validated JPEG
hardware decoding.

## 6. Non-runtime Components

Development and validation may
use additional software that is
not part of the inspected native
plugin dependency closure.

Examples include:

- GCC and GNU binutils.
- Meson and Ninja.
- Python 3.
- Bash.
- FFmpeg and libx264.
- GStreamer Libav.
- Standard GStreamer elements.
- Linux diagnostic utilities.

These components remain subject
to their respective licenses.

The project does not distribute
a complete compiler toolchain or
software encoder implementation.

The software decoder is used
for reference comparison and
performance evaluation.

See [Build](docs/BUILD.md) and
[Test Methodology](docs/TEST_METHODOLOGY.md).

## 7. Hardware Components

GROTAXE MVX uses the compatible
Linux V4L2 driver and Linlon MVX
hardware decoder.

The following external components
are not supplied as part of the
GROTAXE MVX software archives:

- Linux kernel binaries.
- Hardware-specific kernel modules.
- Device firmware.
- Operating-system images.
- Hardware documentation from
  third-party manufacturers.

These components retain their
respective licensing and ownership
conditions.

The project does not grant
additional redistribution rights
to external hardware firmware.

## 8. Verification Procedures

The installed native component can
be inspected using standard Linux
tools.

For example, with a dedicated
user installation:

```bash
PREFIX="$HOME/.grotaxe-mvx"

PLUGIN="$PREFIX/lib/grotaxe-mvx/lib/gstreamer-1.0/libgstvideo4linux2.so"

readelf -d "$PLUGIN"
ldd -r "$PLUGIN"
```

Use only trusted native artifacts
with dynamic linker diagnostics.

The ELF dynamic section identifies
direct native dependencies.

The dynamic linker output can
identify additional resolved
transitive dependencies.

To inspect a particular Ubuntu
package version:

```bash
dpkg-query -W libc6
dpkg-query -W libgstreamer1.0-0
```

To inspect its copyright information:

```bash
cat /usr/share/doc/libc6/copyright
```

The actual installed dependency
versions may differ after system
maintenance.

Record the observed environment
when investigating compatibility
differences.

## 9. Redistribution Considerations

The official GROTAXE MVX binary
archive does not redistribute
the external operating-system
shared libraries in this inventory.

A downstream distribution that
bundles additional shared libraries,
applications or firmware must
evaluate the applicable conditions
for those components.

The project-level MIT License
does not relicense external
dependencies.

The modified GStreamer native
component remains subject to
its applicable LGPL terms.

See [Licensing](LICENSING.md).

## 10. Inventory Limitations

The dependency inventory is based
on the inspected native plugin
and the validated reference
software environment.

It is not a complete software
bill of materials for:

- The entire operating system.
- Every GStreamer plugin.
- Arbitrary application workloads.
- Kernel and firmware internals.
- Dynamically discovered application
  dependencies outside the inspection.
- Every possible development
  environment.

The package license summaries are
informational descriptions rather
than exhaustive file-level legal
determinations.

They do not certify the absence
of vulnerabilities or establish
universal redistribution compliance.

Consult the corresponding original
copyright and license materials
when distributing third-party code.

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
