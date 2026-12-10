<div align="center">

# GROTAXE MVX

### RISC-V Hardware Decoder Compatibility Layer

**Native hardware-accelerated video decoding for GStreamer and Linlon MVX**

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Architecture](https://img.shields.io/badge/architecture-RISC--V64-blue)
![Platform](https://img.shields.io/badge/platform-Linux-lightgrey)
![GStreamer](https://img.shields.io/badge/GStreamer-1.24.2-orange)
![Codec](https://img.shields.io/badge/codec-H.264-green)
![License](https://img.shields.io/badge/license-MIT%20%2F%20LGPL-blue)

**Up to 4.05x decoding speedup · Up to 90.18% CPU time reduction**

21,900 bit-exact validated frames · 166 successful dynamic session transitions

Developed by **GROTAXE**

</div>

---

## Contents

- [Overview](#overview)
- [The problem](#the-problem)
- [The solution](#the-solution)
- [Key features](#key-features)
- [Performance](#performance)
- [Engineering validation](#engineering-validation)
- [Validated platform](#validated-platform)
- [Quick start](#quick-start)
- [Command-line interface](#command-line-interface)
- [Documentation](#documentation)
- [Source and reproducibility](#source-and-reproducibility)
- [Release distribution](#release-distribution)
- [Compatibility boundaries](#compatibility-boundaries)
- [Licensing](#licensing)
- [Acknowledgements](#acknowledgements)

## Overview

GROTAXE MVX is an open-source hardware decoder
compatibility layer for native RISC-V Linux systems.

It enables a validated H.264 hardware decoding path
through GStreamer on the Linlon MVX video processing
unit, using the existing Linux V4L2 driver.

The project combines device-specific multimedia
compatibility engineering, controlled hardware session
management, native RISC-V compilation, functional
validation and comparative performance research.

It is distributed as a compact standalone runtime
with an installation manager, command-line interface
and corresponding source distribution.

The reference implementation is validated on the
Orange Pi RV2 platform equipped with the Ky X1 SoC.

## The problem

The presence of a hardware video decoder does not
automatically guarantee that a general-purpose
multimedia framework can use it correctly.

Device capability classification, output configuration,
buffer handling and hardware session transitions can
prevent otherwise available hardware acceleration
from becoming operational.

As a result, applications may depend on CPU-based
software decoding even when dedicated video processing
hardware is available.

On resource-constrained systems, this can limit
multimedia throughput and increase the CPU execution
time required for video processing.

## The solution

GROTAXE MVX provides targeted compatibility mechanisms
within the GStreamer Video4Linux2 subsystem.

The implementation makes the validated MVX hardware
decoding path available through the existing
GStreamer framework.

```mermaid
flowchart TD
    A["GStreamer application"]
    B["GROTAXE MVX runtime"]
    C["Modified Video4Linux2 plugin"]
    D["Linux V4L2 interface"]
    E["Linlon MVX hardware decoder"]
    F["Decoded NV12 video"]

    A --> B --> C --> D --> E --> F
```

The runtime selects the compatibility plugin through
a process-local GStreamer environment and private
registry.

The original system plugin remains available.

GROTAXE MVX does not implement a new H.264 codec
or replace the Linux kernel driver.

It enables practical access to the existing hardware
decoding functionality through a validated userspace
implementation.

## Key features

### Hardware decoding

- Native Linux riscv64 execution.
- GStreamer 1.24.2 integration.
- Linlon MVX hardware decoder compatibility.
- H.264 hardware decoding.
- NV12 decoded output.
- V4L2 MMAP buffer operation.
- Validated HD and Full HD workloads.
- Representative Baseline, Main and High Profile support.
- Validated streams containing B-frames.
- Tested HD/FHD/HD dynamic resolution transitions.

### Engineering mechanisms

- Device-specific decoder capability handling.
- Initial CAPTURE configuration management.
- Controlled empty-buffer recycling.
- Explicit format initialization state.
- Hardware session lifecycle management.
- Decoder drain and state integrity.
- Process-local device descriptor verification.
- Bounded failure handling.

### Runtime and deployment

- User-space installation without root privileges.
- Dedicated installation prefix.
- Process-local plugin selection.
- Private GStreamer registry.
- Native plugin SHA-256 verification.
- Compatibility checks and detailed diagnostics.
- Reference-based functional self-testing.
- Controlled installation and removal.
- Corresponding source distribution.
- Bit-exact binary reproduction in the validated environment.

## Performance

The comparative benchmark campaign evaluates software
decoding against the GROTAXE MVX hardware decoding path.

| Metric | Result |
|---|---:|
| Maximum decoding speedup | **4.05x** |
| Maximum CPU time reduction | **90.18%** |
| Mean CPU time reduction | **79.05%** |
| Highest median throughput | **143.39 FPS** |
| Full HD 60 FPS scenario throughput | **111.44 FPS** |

### Comparative decoding results

| Scenario | Software FPS | MVX FPS | Speedup | CPU time reduction |
|---|---:|---:|---:|---:|
| 720p30 | 41.91 | 103.28 | 2.46x | 70.91% |
| 720p60 | 55.32 | 143.39 | 2.59x | 70.88% |
| 1080p30 | 26.49 | 93.55 | 3.53x | 81.33% |
| 1080p60 | 31.00 | 111.44 | 3.60x | 81.95% |
| 1080p30 High + B-frames | 22.44 | 90.88 | 4.05x | 90.18% |

```mermaid
xychart-beta
    title "Software vs GROTAXE MVX decoding throughput"
    x-axis ["720p30", "720p60", "1080p30", "1080p60", "High-B"]
    y-axis "Frames per second" 0 --> 160
    bar [42, 55, 26, 31, 22]
    bar [103, 143, 94, 111, 91]
```

The first series represents software decoding.
The second series represents hardware decoding.

The chart uses rounded values for visualization.
The table contains the reported decimal measurements.

The benchmark configuration uses eight CPU cores
at a fixed 1.6 GHz, passive copper heatsinks,
equivalent H.264 inputs, NV12 output and a
non-rendering sink.

No decoded raw video is written to disk during
the comparative benchmark executions.

The reported CPU time reduction refers to
accumulated user and system execution time,
not electrical power consumption or total
system CPU utilization.

The reported results characterize the evaluated
decoding pipelines rather than guaranteed
performance for every application.

Full results and experimental procedures:

- [Performance benchmarks](docs/BENCHMARKS.md)
- [Test methodology](docs/TEST_METHODOLOGY.md)
- [Public benchmark dataset](tests/benchmarks.tsv)

## Engineering validation

GROTAXE MVX evaluates decoded output correctness
in addition to decoding performance.

| Validation metric | Result |
|---|---:|
| Cumulative bit-exact decoded frames | 21,900 |
| Successful dynamic session transitions | 166 |
| Frame-exact test sessions | 37 |
| Full regression matrix | 12 / 12 |
| Full regression frames | 1,200 / 1,200 |
| Principal stability workload | 600.030 seconds |
| Principal stability frames | 18,000 |
| Principal stability dynamic transitions | 140 |
| Principal decoded data volume | 32.14 GB |
| Final distribution acceptance | 300 / 300 frames |
| Post-reboot functional acceptance | PASS |
| Native binary reproducibility | Bit-exact |

The cumulative totals include repeated functional
workloads, stability tests and deployment acceptance.

The comparative benchmark campaign separately
contains 30 measured runs and 2,520 counted frames.

The stability evaluation confirms exact decoded output,
controlled hardware session transitions and recovery
of the observed CMA and DMA-BUF resource state.

The 10-minute stability workload uses active cooling
and is distinct from the passive-cooling throughput
benchmarks.

The validation is bounded by the documented hardware,
software, media configurations and execution duration.

Further information:

- [Engineering achievements](docs/ACHIEVEMENTS.md)
- [Functional validation](docs/VALIDATION.md)
- [Stability and resource evaluation](docs/STABILITY.md)

## Validated platform

| Component | Configuration |
|---|---|
| Board | Orange Pi RV2 |
| SoC | Ky X1 |
| CPU architecture | RISC-V64 |
| CPU cores | 8 |
| Memory | 8 GB |
| Operating system | Ubuntu 24.04.5 LTS |
| Kernel | 6.6.63-ky |
| ABI | LP64D |
| GStreamer | 1.24.2 |
| Hardware decoder | Linlon MVX |
| Kernel driver | mvx |
| Reference device | /dev/video0 |
| Input codec | H.264 |
| Decoded output | NV12 |
| Queue memory mode | MMAP |

The hardware driver, firmware and compatible
system libraries must already be available.

GROTAXE MVX does not automatically configure
missing kernel or firmware functionality.

Other RISC-V boards and software environments
require separate compatibility evaluation.

See [Hardware](docs/HARDWARE.md) and
[Compatibility](docs/COMPATIBILITY.md).

## Quick start

### 1. Verify the environment

```bash
uname -m
uname -r
gst-inspect-1.0 --version
ls -l /dev/video0
```

The validated architecture is riscv64.

The required GStreamer version is 1.24.2.

The executing user must have appropriate
access to the compatible hardware device.

### 2. Download the binary distribution

Obtain these files from the project's release:

- `grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz`
- `SHA256SUMS`

Verify the downloaded binary archive:

```bash
printf '%s  %s\n' \
    7525828a9d7f7940d3b096ad242f3132576342b15f369dda6470c8b0da98cd56 \
    grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz |
    sha256sum -c -
```

Stop if checksum verification fails.

### 3. Extract and verify

```bash
EXTRACT=$(mktemp -d)

tar -xzf \
    grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz \
    -C "$EXTRACT"

cd "$EXTRACT/grotaxe-mvx"

sha256sum -c SHA256SUMS
```

All package checksums must match before
executing the installation script.

### 4. Install

The following example uses a dedicated
user-owned prefix.

For a new installation:

```bash
mkdir -m 700 "$HOME/.grotaxe-mvx"

./install.sh --prefix "$HOME/.grotaxe-mvx"
```

If the directory already exists, inspect its
ownership, permissions and contents first.

The installer also supports the standard
user-local installation prefix.

See the full [Installation guide](docs/INSTALLATION.md)
for requirements, alternative installation paths
and removal procedures.

### 5. Verify the runtime

```bash
MVX="$HOME/.grotaxe-mvx/bin/grotaxe-mvx"

"$MVX" --version
"$MVX" verify
"$MVX" check
"$MVX" doctor
```

### 6. Run hardware decoding

Using a compatible H.264 elementary stream:

```bash
"$MVX" run -- \
    gst-launch-1.0 \
    filesrc location=sample.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12 \
    ! fakesink sync=false
```

This example decodes video without rendering
or storing the raw decoded output.

### 7. Validate decoded output

With a matching software-generated NV12 reference:

```bash
"$MVX" self-test sample.h264 reference.nv12
```

See [Usage](docs/USAGE.md) for instructions on
generating synthetic media and matching reference files.

## Command-line interface

| Command | Description |
|---|---|
| `--help` | Display available commands |
| `--version` | Display product version |
| `--build-info` | Display native binary information |
| `verify` | Verify native plugin integrity |
| `check` | Verify runtime compatibility |
| `doctor` | Display detailed diagnostics |
| `inspect` | Inspect the registered hardware decoder |
| `run` | Launch an application in the configured runtime |
| `self-test` | Compare hardware output with a reference |

The CLI uses a private GStreamer registry
and explicitly selects the compatibility plugin.

It does not replace the original system plugin.

Applications launched through the CLI retain
the permissions of the executing user.

## Documentation

### Product and architecture

| Document | Description |
|---|---|
| [Overview](docs/OVERVIEW.md) | Product purpose and technical scope |
| [Architecture](docs/ARCHITECTURE.md) | Native implementation and hardware lifecycle |
| [Hardware](docs/HARDWARE.md) | Reference hardware and accelerator configuration |
| [Compatibility](docs/COMPATIBILITY.md) | Validated platform and media support |
| [Limitations](docs/LIMITATIONS.md) | Explicit release boundaries |

### Installation and operation

| Document | Description |
|---|---|
| [Installation](docs/INSTALLATION.md) | Installation, dependencies and removal |
| [Usage](docs/USAGE.md) | CLI and decoding pipeline examples |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Diagnostics and controlled recovery |

### Performance and research

| Document | Description |
|---|---|
| [Benchmarks](docs/BENCHMARKS.md) | Comparative performance measurements |
| [Test methodology](docs/TEST_METHODOLOGY.md) | Experimental procedures and acceptance criteria |
| [Achievements](docs/ACHIEVEMENTS.md) | Engineering results and contributions |
| [Validation](docs/VALIDATION.md) | Functional and deployment acceptance |
| [Stability](docs/STABILITY.md) | Continuous decoding and resource evaluation |
| [Public test data](tests/README.md) | Machine-readable experimental summaries |

### Build, licensing and security

| Document | Description |
|---|---|
| [Build](docs/BUILD.md) | Native compilation and reproducibility |
| [Licensing](LICENSING.md) | MIT and LGPL licensing architecture |
| [Third-party components](THIRD_PARTY.md) | External dependencies and attribution |
| [Security](SECURITY.md) | Security boundaries and vulnerability reporting |

### Release information

- [Changelog](CHANGELOG.md)
- [Release notes](RELEASE_NOTES.md)

## Source and reproducibility

The GStreamer-derived implementation is based on
the Ubuntu source package:

    gst-plugins-good1.0
    1.24.2-1ubuntu1.10

The complete corresponding source distribution
includes the exact source base, ordered patches,
modification notices, original runtime scripts
and native build tooling.

The source bundle supports reproduction of the
reference native plugin in the validated
build environment.

The supplied native build procedure is:

```bash
./build.sh ../grotaxe-mvx-build
```

Execute this command from the verified,
complete corresponding source bundle.

The repository's source inspection directory
does not independently constitute the complete
standalone build bundle.

Further information:

- [Native build documentation](docs/BUILD.md)
- [Source components](source/README.md)
- [Toolchain manifest](source/manifests/toolchain.txt)
- [Patch series](source/patches/series)
- [Native plugin checksum](source/manifests/expected-plugin.sha256)

## Release distribution

| Artifact | Purpose | Approximate size |
|---|---|---:|
| grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz | Binary distribution | 192 KiB |
| grotaxe-mvx-v0.1.0-source.tar.gz | Corresponding source | 8 MiB |
| SHA256SUMS | Release integrity manifest | Small text file |

The packaged runtime occupies approximately
532 KiB on the reference filesystem,
excluding external dependencies and cache data.

The distributed native plugin size is
384,920 bytes.

The binary distribution does not bundle
the operating system, complete GStreamer runtime,
system shared libraries or proprietary firmware.

See [Release notes](RELEASE_NOTES.md)
for artifact checksums and release details.

## Compatibility boundaries

The validated release scope is H.264 hardware
decoding through the MVX V4L2 interface,
using NV12 output and MMAP queue modes.

The project does not claim validated support for:

- All RISC-V systems or hardware video decoders.
- H.265/HEVC hardware decoding.
- Hardware video encoding.
- High 10 decoding.
- 4K decoding.
- End-to-end zero-copy operation.
- GPU acceleration.
- Concurrent decoder workloads.
- Multi-hour production reliability.
- Arbitrary application integration.

Process-local runtime configuration is not
an operating-system security sandbox.

See [Limitations](docs/LIMITATIONS.md).

## Licensing

GROTAXE MVX is a multi-license open-source project.

Original GROTAXE components, including the CLI,
installation tooling, build scripts and original
documentation, are licensed under the MIT License.

The modified GStreamer component and its
compatibility patches retain the applicable
original LGPL terms.

Original source copyright and attribution notices
are preserved.

The external libraries, Linux driver and
device firmware retain their respective licenses.

- [MIT License](LICENSES/MIT.txt)
- [LGPL version 2.1 text](LICENSES/LGPL-2.1.txt)
- [LGPL version 2.0 text](LICENSES/LGPL-2.0.txt)
- [GPL version 2.0 text](LICENSES/GPL-2.0.txt)
- [Licensing policy](LICENSING.md)
- [Third-party components](THIRD_PARTY.md)

## Acknowledgements

GROTAXE MVX builds upon the work of the
GStreamer community, Linux multimedia developers,
RISC-V ecosystem contributors and the maintainers
of the relevant Ubuntu software packages.

Original GStreamer attribution:

- [AUTHORS](third-party/gstreamer/AUTHORS)
- [COPYRIGHT](third-party/gstreamer/COPYRIGHT)
- [COPYING](third-party/gstreamer/COPYING)

---

<div align="center">

**GROTAXE MVX v0.1.0**

Hardware compatibility. Native RISC-V engineering.
Evidence-based optimization.

Developed by **GROTAXE**

Copyright (c) 2026 GROTAXE — original components.

</div>
