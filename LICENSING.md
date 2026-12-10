# GROTAXE MVX — Licensing and Copyright

**Original Software, GStreamer-derived Code and Third-party Components**

Version: 0.1.0
Developer: GROTAXE

Copyright (c) 2026 GROTAXE
for the original GROTAXE components.

---

## Contents

- [Licensing overview](#1-licensing-overview)
- [Original GROTAXE components](#2-original-grotaxe-components)
- [MIT License](#3-mit-license)
- [GStreamer-derived components](#4-gstreamer-derived-components)
- [LGPL version information](#5-lgpl-version-information)
- [Copyright and attribution](#6-copyright-and-attribution)
- [Modification notices](#7-modification-notices)
- [Corresponding source distribution](#8-corresponding-source-distribution)
- [Binary distribution](#9-binary-distribution)
- [External dependencies](#10-external-dependencies)
- [Redistribution](#11-redistribution)
- [Hardware firmware and drivers](#12-hardware-firmware-and-drivers)
- [Codec and patent considerations](#13-codec-and-patent-considerations)
- [Names and trademarks](#14-names-and-trademarks)
- [Warranty and liability](#15-warranty-and-liability)
- [License inventory](#16-license-inventory)

---

## 1. Licensing Overview

GROTAXE MVX is a multi-license
open-source software project.

The distribution combines original
GROTAXE software with a modified
GStreamer component.

The applicable license depends on
the particular file or component.

The MIT License applies to the
original GROTAXE components identified
in this document.

The GStreamer-derived implementation
retains its applicable original
GNU Library/Lesser General Public
License terms.

Third-party materials remain subject
to their respective licensing terms.

The project-level MIT License does
not replace the original licenses
of GStreamer or other third-party code.

## 2. Original GROTAXE Components

Copyright (c) 2026 GROTAXE.

The following original components
are licensed under the MIT License.

| Component | License |
|---|---|
| Command-line interface | MIT |
| Installation manager | MIT |
| Installer | MIT |
| Uninstaller | MIT |
| Original build scripts | MIT |
| Original project documentation | MIT |

Relevant repository locations include:

- `runtime-source/bin/grotaxe-mvx`
- `runtime-source/scripts/manage-install.py`
- `runtime-source/install.sh`
- `runtime-source/uninstall.sh`
- `source/build.sh`
- Original project documentation.

This declaration applies to original
GROTAXE material and does not claim
ownership of upstream code.

Existing third-party notices take
precedence for the material to
which they apply.

## 3. MIT License

The MIT License permits broad use,
modification and redistribution
of the covered original components,
subject to its terms.

Redistributed copies or substantial
portions of the MIT-covered software
must retain the applicable copyright
and permission notices.

The complete MIT License text is:

[LICENSES/MIT.txt](LICENSES/MIT.txt)

The binary and corresponding source
distributions also include the
original project MIT License text.

This section is an explanatory
summary.

The actual license text defines the
applicable rights and conditions.

## 4. GStreamer-derived Components

GROTAXE MVX incorporates a modified
GStreamer Video4Linux2 plugin.

The source base is:

    gst-plugins-good1.0
    1.24.2-1ubuntu1.10

The distributed shared object is:

    libgstvideo4linux2.so

The GStreamer-derived implementation
and compatibility patches remain
subject to the applicable LGPL
terms of the original source files.

The MIT License is not used to
relicense these derived components.

The supplied corresponding source
includes the original source base
and ordered compatibility modifications.

GStreamer remains a separate
upstream open-source project.

Upstream licensing information:

https://gstreamer.freedesktop.org/documentation/frequently-asked-questions/licensing.html

## 5. LGPL Version Information

The modified GStreamer source files
retain their original LGPL version 2-or-later
notices.

These source notices are preserved
rather than replaced with a blanket
project-wide license declaration.

The supplied license text is the
GNU Lesser General Public License,
version 2.1.

See:

[LICENSES/LGPL-2.1.txt](LICENSES/LGPL-2.1.txt)

The original file-level notices
determine the available licensing
terms for the corresponding files.

Where applicable, the later-version
permission allows use of the
LGPL version 2.1 terms.

The presence of the LGPL version 2.1
license text does not erase the
original version 2-or-later notices.

The source distribution contains
the original GStreamer copyright
and licensing information.

## 6. Copyright and Attribution

Original GStreamer copyright notices
and author attribution are preserved.

The repository includes:

- [GStreamer AUTHORS](third-party/gstreamer/AUTHORS)
- [GStreamer COPYRIGHT](third-party/gstreamer/COPYRIGHT)
- [GStreamer COPYING](third-party/gstreamer/COPYING)

GROTAXE attribution identifies the
original project components and
the corresponding compatibility work.

It does not transfer or replace
the copyright ownership of upstream
contributors.

The original source archive retains
its applicable source-level notices.

Redistributors must preserve notices
required by the relevant licenses.

## 7. Modification Notices

The corresponding source distribution
includes a dedicated modification-notice
patch:

[source/patches/modification-notices.patch](source/patches/modification-notices.patch)

The modified source files retain
their original license notices and
include dated modification notices.

This identifies the project-specific
changes while preserving original
attribution.

The complete patch order is defined
by:

[source/patches/series](source/patches/series)

The notice patch is part of the
supplied corresponding source
reconstruction procedure.

## 8. Corresponding Source Distribution

The corresponding source archive is:

    grotaxe-mvx-v0.1.0-source.tar.gz

It contains:

- Exact Ubuntu GStreamer source base.
- Ordered functional compatibility patches.
- Dated modification notices.
- Native build script.
- Reference toolchain information.
- Expected native plugin checksum.
- Original runtime source.
- Applicable license materials.
- Original attribution information.

The corresponding source distribution
is provided alongside the binary
distribution of the same version.

Binary distribution must remain
consistent with the applicable
corresponding-source requirements.

The supplied build instructions
describe how to reconstruct the
native component.

See [Build](docs/BUILD.md).

## 9. Binary Distribution

The binary distribution is:

    grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz

It includes:

- Modified GStreamer V4L2 plugin.
- Original GROTAXE runtime tooling.
- Installation and removal tooling.
- File-integrity manifest.
- License and attribution materials.

The binary distribution does not
bundle the complete operating system,
external system libraries or device
firmware.

The applicable license scope depends
on the included component.

The presence of MIT-licensed scripts
in the archive does not change the
license of the GStreamer-derived
native plugin.

## 10. External Dependencies

GROTAXE MVX dynamically depends
on components supplied by the
target operating system.

These dependencies retain their
respective licenses.

They include components licensed
under LGPL, MIT, BSD, zlib and
other terms.

Some corresponding distribution
source packages include files
subject to GPL or additional
file-specific licenses.

The complete package-level copyright
records must be consulted when
determining the applicable terms.

The dependency inventory is:

[Third-party Components](THIRD_PARTY.md)

The project does not relicense
external system libraries.

## 11. Redistribution

Redistribution must comply with
the terms applicable to each
distributed component.

For original MIT-covered material,
retain the required copyright
and permission notices.

For the GStreamer-derived component,
observe the applicable LGPL terms,
including requirements concerning
modifications, notices and corresponding
source availability.

When distributing a modified native
plugin, ensure that the corresponding
source describes that actual binary
and includes the relevant build
materials.

The original GROTAXE MVX reference
checksum must not be used to
misrepresent a different binary.

If additional third-party libraries
are bundled into another distribution,
their applicable redistribution
conditions must be evaluated separately.

The existing source archive retains
the original source package licensing
information, including notices for
files not compiled into the native
plugin.

Redistributors remain responsible for
the license compliance of their
own complete distribution.

Nothing in this document limits
rights expressly granted by an
applicable open-source license.

## 12. Hardware Firmware and Drivers

The project uses the existing
Linux V4L2 infrastructure and
compatible Linlon MVX driver.

These external components are
not relicensed by GROTAXE.

Device firmware is not included
in the binary or corresponding
source distributions.

Obtain the required hardware firmware
through authorized platform sources.

The software license does not
automatically grant rights to
redistribute third-party proprietary
firmware.

## 13. Codec and Patent Considerations

The validated multimedia path
processes H.264 encoded video.

Open-source software licensing and
codec-related patent rights are
separate matters.

The project does not represent that
its software licenses provide all
patent rights or authorizations
that may be relevant to every
use or distribution of H.264
technology.

Applicable requirements may depend
on the jurisdiction and intended
deployment.

Users and redistributors should
evaluate their own relevant
legal requirements.

## 14. Names and Trademarks

GStreamer, Linux, RISC-V,
Orange Pi and other third-party
names identify relevant technologies,
projects or hardware.

Their use in this documentation
describes the technical environment
and compatibility scope.

No affiliation, endorsement or
official certification by the
corresponding organizations is
claimed.

The applicable rights in third-party
names and trademarks remain with
their respective holders.

## 15. Warranty and Liability

GROTAXE MVX is distributed under
the warranty and liability terms
contained in its applicable licenses.

The original MIT-covered components
are provided under the MIT License.

The GStreamer-derived components
remain subject to the applicable
LGPL warranty and liability terms.

The documented test results do
not establish a general warranty
of compatibility, performance,
security or continuous availability.

This document does not modify
the applicable license terms or
exclude rights that cannot legally
be excluded.

## 16. License Inventory

### Additional source-distribution license texts

The corresponding source distribution also includes
complete reference texts for the following licenses:

- [GNU GPL version 2.0](LICENSES/GPL-2.0.txt)
- [GNU Library GPL version 2.0](LICENSES/LGPL-2.0.txt)
- [GNU LGPL version 2.1](LICENSES/LGPL-2.1.txt)

The source archive provides these three reference
texts in its LICENSES directory.

They supplement the original upstream COPYING and
copyright materials, which remain unchanged.

The additional texts cover applicable licensing
conditions in the complete distributed source tree.
They do not change the license of any individual
source file or relicense the original GROTAXE
components.

File-specific copyright and license notices remain
applicable. The inclusion of GPL license text does
not constitute a project-wide GPL license declaration.


| Material | Repository location |
|---|---|
| Project license entry | LICENSE |
| Original project MIT License | LICENSES/MIT.txt |
| LGPL version 2.1 text | LICENSES/LGPL-2.1.txt |
| GStreamer author information | third-party/gstreamer/AUTHORS |
| GStreamer copyright information | third-party/gstreamer/COPYRIGHT |
| GStreamer original license text | third-party/gstreamer/COPYING |
| Runtime package licensing | runtime-source/LICENSING.md |
| Source modification notices | source/patches/modification-notices.patch |
| Dependency information | THIRD_PARTY.md |

The corresponding release archives
include their applicable licensing
and attribution materials.

For a specific component, consult
the original license text and
source-level notices.

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
