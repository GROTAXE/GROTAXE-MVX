# GROTAXE MVX — Product Overview

**RISC-V Hardware Decoder Compatibility Layer**

Version: 0.1.0  
Developer: GROTAXE  
Project type: Open-source software and engineering research

---

## Contents

- [Introduction](#1-introduction)
- [The problem](#2-the-problem)
- [The solution](#3-the-solution)
- [Product objectives](#4-product-objectives)
- [Key capabilities](#5-key-capabilities)
- [Performance](#6-performance)
- [Engineering validation](#7-engineering-validation)
- [Practical applications](#8-practical-applications)
- [Deployment model](#9-deployment-model)
- [Supported environment](#10-supported-environment)
- [Project philosophy](#11-project-philosophy)
- [Scope and limitations](#12-scope-and-limitations)
- [Further documentation](#13-further-documentation)

---

## 1. Introduction

GROTAXE MVX is a native RISC-V hardware decoder compatibility
layer designed to enable reliable H.264 hardware-accelerated
video decoding through the GStreamer multimedia framework
on Linux systems equipped with a compatible Linlon MVX
video processing unit.

The project addresses software interoperability limitations
between the GStreamer Video4Linux2 subsystem and the hardware
decoder driver.

It provides a targeted compatibility implementation that
allows applications to use existing hardware decoding
capabilities instead of relying exclusively on CPU-based
video decoding.

GROTAXE MVX combines:

- Native RISC-V software engineering.
- Multimedia framework compatibility.
- Hardware-accelerated video processing.
- Hardware session lifecycle management.
- Runtime isolation.
- Reproducible compilation.
- Performance and reliability validation.

The project is distributed as a standalone software package
and as a complete corresponding source distribution.

## 2. The Problem

The presence of a hardware video accelerator does not
necessarily guarantee that a multimedia application can
use it successfully.

Hardware acceleration depends on the interoperability of
multiple software and hardware components:

- The physical video processing unit.
- Device firmware.
- The Linux kernel driver.
- The V4L2 device interface.
- Multimedia framework capabilities.
- Buffer management.
- Format negotiation.
- Application-level decoder selection.

A hardware decoder may be available at the kernel level
while remaining inaccessible through a standard multimedia
framework.

On the validated Linlon MVX platform, the device exposes
compressed and uncompressed formats in a way that does not
satisfy the standard GStreamer decoder classification logic.

As a result, the standard V4L2 plugin may fail to register
the corresponding H.264 hardware decoder.

Decoder registration alone is also insufficient.

Successful hardware decoding requires correct initialization,
buffer handling, stream draining, resolution negotiation
and management of the hardware decoding session.

Without these mechanisms, a pipeline may fail to produce
valid frames, encounter interrupted decoding or experience
errors during dynamic format changes.

Software-based decoding can remain functional under these
conditions, but it transfers the computational workload
to the general-purpose CPU.

For resource-constrained systems, this can reduce available
processing capacity for other applications and services.

## 3. The Solution

GROTAXE MVX provides a modified GStreamer V4L2 compatibility
implementation specifically addressing the validated
Linlon MVX decoding interface.

The product enables a compatible GStreamer pipeline to
access the hardware H.264 decoder through the existing
Linux V4L2 infrastructure.

Its architecture includes six functional compatibility
mechanisms:

1. Hardware decoder registration compatibility.
2. Initial CAPTURE queue reconfiguration.
3. Empty CAPTURE buffer handling.
4. Format epoch management.
5. Controlled hardware session lifecycle management.
6. Decoder drain flow and state integrity management.

These mechanisms work together to establish a reliable
hardware decoding path.

The product does not replace the physical decoder,
implement a new video codec or introduce a new kernel
driver.

Instead, it resolves interoperability problems within
the userspace multimedia framework.

The native implementation is accompanied by a command-line
interface, installation tools, integrity verification
and a reproducible source build system.

## 4. Product Objectives

The primary objective of GROTAXE MVX is to make existing
hardware video decoding capabilities usable through
GStreamer on the validated RISC-V platform.

The engineering objectives are:

- Enable hardware decoder discovery and registration.
- Produce correct decoded video frames.
- Reduce CPU processing time.
- Improve decoding throughput.
- Support validated H.264 profiles and stream configurations.
- Handle dynamic resolution transitions.
- Maintain controlled hardware session lifecycle behavior.
- Recover hardware resources after decoding.
- Preserve the original system multimedia installation.
- Provide transparent and reproducible source compilation.
- Enable deployment without privileged runtime execution.

The project prioritizes measurable functional correctness
and reliability alongside performance improvements.

Hardware acceleration is considered useful only when the
decoded output remains correct and the hardware resources
can be recovered reliably.

## 5. Key Capabilities

### Native RISC-V execution

GROTAXE MVX is compiled natively for the Linux riscv64
architecture using the LP64D ABI.

The distributed plugin does not require CPU architecture
emulation or binary translation.

### H.264 hardware decoding

The compatibility layer provides access to the existing
Linlon MVX H.264 hardware decoder through GStreamer
and Video4Linux2.

The validated output format is NV12.

### CPU offloading

Video decoding operations are delegated to the hardware
video processing unit where supported by the driver.

The CPU continues to manage application execution,
multimedia pipelines, buffer handling and other required
userspace operations.

### Dynamic resolution handling

GROTAXE MVX supports validated H.264 streams containing
resolution transitions.

The tested transition sequence includes:

    1280x720 -> 1920x1080 -> 1280x720

Resolution changes are handled through controlled
reconfiguration and hardware session management.

### Process-local integration

The modified GStreamer plugin is loaded through an
explicitly configured process environment.

A separate GStreamer registry prevents the compatibility
layer from requiring replacement of the system-wide plugin.

Applications outside the configured environment can continue
using the original system GStreamer installation.

### User-space deployment

The product supports installation into a user-owned prefix.

Installation does not require replacing system libraries,
modifying the kernel, installing firmware or changing
device permissions.

The required hardware access permissions and dependencies
must already be available on the target system.

### Reproducible compilation

The corresponding source distribution includes the exact
Ubuntu GStreamer source base, ordered compatibility patches,
build tooling and integrity manifests.

Bit-exact reproduction of the distributed native plugin
has been demonstrated in the validated build environment.

## 6. Performance

The GROTAXE MVX performance evaluation compares software
H.264 decoding with the hardware-accelerated decoding path.

Both paths produce NV12 video output.

The measured performance improvements depend on the input
stream, resolution, frame structure and test environment.

### Performance highlights

| Metric | Measured result |
|---|---:|
| Maximum decoding speedup | 4.05x |
| Maximum CPU time reduction | 90.18% |
| Mean CPU time reduction across five scenarios | 79.05% |
| Highest median decoding throughput | 143.39 FPS |
| Full HD 60 FPS scenario throughput | 111.44 FPS |

### Decoding throughput

| Scenario | Software FPS | Hardware FPS |
|---|---:|---:|
| 720p30 | 41.91 | 103.28 |
| 720p60 | 55.32 | 143.39 |
| 1080p30 | 26.49 | 93.55 |
| 1080p60 | 31.00 | 111.44 |
| 1080p High Profile with B-frames | 22.44 | 90.88 |

Performance measurements were conducted on an Orange Pi RV2
with a Ky X1 processor operating at a fixed CPU frequency
of 1.6 GHz.

The benchmark configuration used passive copper heatsinks.

The measurements compare complete decoding pipelines with
a non-rendering output sink, without writing decoded raw
video frames to disk.

The reported CPU time reduction represents a reduction in
accumulated processor execution time for the measured
workload. It is not a direct measurement of power
consumption, energy efficiency or system-wide CPU usage.

The maximum results refer to the best measured scenario,
not a guaranteed improvement for every video stream.

See [Benchmarks](BENCHMARKS.md) and
[Test Methodology](TEST_METHODOLOGY.md) for the complete
measurement conditions and interpretation.

## 7. Engineering Validation

GROTAXE MVX is evaluated through functional, regression,
stability and deployment testing.

The validation campaign for the v0.1.0 decoder
implementation includes:

| Validation metric | Result |
|---|---:|
| Bit-exact validated frames | 21,900 |
| Successful dynamic session transitions | 166 |
| Continuous stability test | 10 minutes |
| Fixed-resolution regression coverage | PASS |
| Dynamic-resolution regression coverage | PASS |
| Hardware resource recovery | PASS |
| Post-reboot operation | PASS |
| Runtime installation and removal | PASS |
| Native binary reproducibility | Bit-exact |

The frame and transition totals represent cumulative
results across successful validation sessions, including
repeated tests of the same workloads.

They do not represent unique video frames or the result
of a single continuous execution.

The final distribution acceptance includes three hardware
decoding scenarios containing a total of 300 frames,
all of which match the software-generated NV12 reference
output byte-for-byte.

The acceptance process also verifies:

- Package integrity.
- Correct plugin selection.
- Cold and warm registry operation.
- Dynamic resolution transitions.
- Hardware resource recovery.
- Installation and removal.
- Preservation of the original system multimedia components.

For detailed evidence and test scope, see
[Validation](VALIDATION.md) and [Stability](STABILITY.md).

## 8. Practical Applications

GROTAXE MVX is intended to provide a reusable multimedia
compatibility component for RISC-V development.

Potential application areas include:

| Application area | Potential benefit |
|---|---|
| Multimedia applications | Hardware H.264 decoding |
| Video playback pipelines | Reduced CPU decoding workload |
| Video monitoring | Hardware-assisted stream decoding |
| Embedded Linux systems | Improved computational resource availability |
| Edge computing | CPU offloading for multimedia processing |
| Multimedia research | Investigation of V4L2 and hardware interoperability |
| RISC-V software development | Native multimedia compatibility |
| Custom GStreamer applications | Explicit hardware decoder integration |

These areas describe potential integration opportunities.

Compatibility with individual applications requires
separate testing. GROTAXE MVX does not claim that every
multimedia application automatically supports or selects
the hardware decoder.

## 9. Deployment Model

GROTAXE MVX is available through two distributions.

### Binary distribution

The binary distribution provides:

- Native RISC-V GStreamer compatibility plugin.
- GROTAXE MVX command-line interface.
- Installation manager.
- Installer and uninstaller.
- Integrity manifest.
- License texts and attribution notices.

The compressed binary distribution is approximately
192 KiB in size.

The packaged runtime occupies approximately 532 KiB
on the validated filesystem.

These figures exclude existing system dependencies,
device firmware, kernel drivers and generated registry
cache files.

### Source distribution

The corresponding source distribution provides:

- Exact Ubuntu GStreamer source base.
- Ordered functional compatibility patches.
- Modification notice patch.
- Native build script.
- Toolchain information.
- Reference binary checksum.
- Runtime script source code.
- Licensing and attribution materials.
- Integrity manifest.

The compressed source distribution is approximately 8 MiB.

Both distributions are accompanied by SHA-256 integrity
checksums.

## 10. Supported Environment

GROTAXE MVX v0.1.0 is validated on the following
hardware and software configuration:

| Component | Validated configuration |
|---|---|
| Hardware platform | Orange Pi RV2 |
| SoC | Ky X1 |
| CPU architecture | RISC-V64 |
| CPU cores | 8 |
| CPU test frequency | 1.6 GHz |
| System memory | 8 GB |
| Hardware decoder | Linlon MVX |
| Operating system | Ubuntu 24.04.5 LTS |
| Linux kernel | 6.6.63-ky |
| GStreamer | 1.24.2 |
| ABI | LP64D |
| Video codec | H.264 |
| Decoded output | NV12 |
| Validated memory mode | MMAP |

The validated platform is the reference hardware
environment for this release.

Compatibility with other systems depends on their
hardware decoder, kernel driver, firmware and
multimedia software configuration.

See [Hardware](HARDWARE.md) and
[Compatibility](COMPATIBILITY.md).

## 11. Project Philosophy

GROTAXE MVX is built around the principle that the
practical value of an open hardware ecosystem depends
on accessible and reliable software support.

The RISC-V instruction set provides an open
architectural foundation. However, the usability of
individual hardware accelerators also depends on
device-specific implementations and software
interoperability.

GROTAXE MVX addresses a specific multimedia
interoperability problem while preserving the original
system environment.

Its development emphasizes:

- Open-source accessibility.
- Native architectural support.
- Evidence-based optimization.
- Reproducibility.
- Explicit compatibility boundaries.
- Controlled system integration.
- Preservation of original software licensing.
- Transparent engineering documentation.

The project is both a functional software product
and a technical contribution to the RISC-V
multimedia ecosystem.

## 12. Scope and Limitations

GROTAXE MVX v0.1.0 focuses on H.264 hardware decoding
through the validated Linlon MVX interface.

It does not provide:

- A new Linux kernel driver.
- A replacement hardware firmware.
- General-purpose GPU acceleration.
- Neural processing acceleration.
- A video encoder.
- Validated HEVC decoding support.
- Validated zero-copy operation.
- Universal support for all RISC-V devices.
- Guaranteed compatibility with every GStreamer application.

The product does not modify CPU frequency policies,
kernel memory configuration or system device permissions.

The available hardware resources and their existing
configuration remain part of the target system.

The complete release boundaries are documented in
[Limitations](LIMITATIONS.md).

## 13. Further Documentation

| Document | Description |
|---|---|
| [Architecture](ARCHITECTURE.md) | Technical implementation and compatibility mechanisms |
| [Hardware](HARDWARE.md) | Reference hardware platform |
| [Compatibility](COMPATIBILITY.md) | Validated software and hardware configuration |
| [Installation](INSTALLATION.md) | Deployment and removal |
| [Usage](USAGE.md) | CLI and multimedia integration |
| [Build](BUILD.md) | Source compilation and reproducibility |
| [Benchmarks](BENCHMARKS.md) | Performance measurements |
| [Test Methodology](TEST_METHODOLOGY.md) | Measurement and validation procedures |
| [Validation](VALIDATION.md) | Functional acceptance results |
| [Stability](STABILITY.md) | Resource and reliability evaluation |
| [Achievements](ACHIEVEMENTS.md) | Engineering outcomes |
| [Limitations](LIMITATIONS.md) | Supported scope and boundaries |
| [Troubleshooting](TROUBLESHOOTING.md) | Runtime diagnostics |
| [Licensing](../LICENSING.md) | Project licensing model |
| [Third-party Components](../THIRD_PARTY.md) | Dependencies and attribution |
| [Security](../SECURITY.md) | Security and responsible operation |

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original GROTAXE components are licensed under the MIT
License. GStreamer-derived components retain their
applicable LGPL terms.
