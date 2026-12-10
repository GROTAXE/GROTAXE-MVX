# GROTAXE MVX — Engineering Achievements

**Hardware Compatibility, Native RISC-V Optimization and Open-source Engineering**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Executive summary](#1-executive-summary)
- [Engineering problem](#2-engineering-problem)
- [Native architecture support](#3-native-architecture-support)
- [Hardware decoder compatibility](#4-hardware-decoder-compatibility)
- [Decoder initialization](#5-decoder-initialization)
- [Buffer integrity](#6-buffer-integrity)
- [Dynamic format management](#7-dynamic-format-management)
- [Hardware session lifecycle](#8-hardware-session-lifecycle)
- [Drain and state integrity](#9-drain-and-state-integrity)
- [Functional correctness](#10-functional-correctness)
- [Performance achievements](#11-performance-achievements)
- [CPU offloading](#12-cpu-offloading)
- [Resource recovery](#13-resource-recovery)
- [Continuous stability](#14-continuous-stability)
- [Runtime and deployment engineering](#15-runtime-and-deployment-engineering)
- [Build reproducibility](#16-build-reproducibility)
- [Distribution engineering](#17-distribution-engineering)
- [System preservation](#18-system-preservation)
- [Open-source and licensing](#19-open-source-and-licensing)
- [Engineering significance](#20-engineering-significance)
- [Achievement summary](#21-achievement-summary)
- [Conclusion](#22-conclusion)

---

## 1. Executive Summary

GROTAXE MVX addresses a multimedia interoperability
problem on a native RISC-V Linux platform equipped
with a Linlon MVX hardware video decoder.

The project provides a functional compatibility
implementation connecting the existing hardware
decoding interface with the GStreamer multimedia
framework.

The principal achievement is the transformation
of available hardware decoding functionality into
a validated and deployable GStreamer decoding path.

The project combines:

- Hardware interface analysis.
- Multimedia framework engineering.
- Native RISC-V software compilation.
- Decoder buffer lifecycle management.
- Dynamic resolution handling.
- Hardware session state management.
- Functional output validation.
- Comparative performance measurement.
- Runtime isolation.
- Installation and distribution engineering.
- Reproducible source compilation.

The result is a standalone open-source software
distribution with corresponding source code and
documented compatibility boundaries.

## 2. Engineering Problem

Modern embedded platforms can contain specialized
hardware accelerators that are not fully accessible
through general-purpose multimedia frameworks.

A kernel-level device can be available while the
application-level decoder remains unavailable
or functionally unreliable.

On the validated Linlon MVX platform, the
interoperability challenge includes device capability
classification, initial output configuration, empty
buffer handling and dynamic hardware session
transitions.

The project addresses these requirements within
the GStreamer V4L2 userspace subsystem.

It does not require replacing the hardware decoder,
implementing a new codec or developing an alternative
Linux kernel driver.

The engineering objective is to make the existing
hardware capability accessible through a controlled
and validated software interface.

## 3. Native Architecture Support

GROTAXE MVX is compiled natively for Linux riscv64.

The distributed shared object uses the LP64D ABI.

The reference native component is:

    libgstvideo4linux2.so

Its execution does not require CPU architecture
emulation or binary translation.

Native compilation establishes compatibility with
the evaluated RISC-V GStreamer runtime and system
library environment.

The project demonstrates the feasibility of
developing, compiling, testing and distributing
specialized multimedia compatibility software
directly on the reference RISC-V platform.

The implementation does not claim custom RVV
software-decoder optimization.

Its primary acceleration mechanism is the existing
hardware VPU.

## 4. Hardware Decoder Compatibility

The project resolves the relevant decoder
classification incompatibility between the
validated MVX device and GStreamer.

The compatibility implementation provides a
device-specific capability interpretation for
H.264 decoding and NV12 output.

The resulting decoder factory is:

    v4l2h264dec

The validated configuration uses H.264 byte-stream
access units and NV12 decoded output.

Both V4L2 queues use MMAP in the validated
decoding configuration.

The implementation preserves the original
GStreamer framework architecture and the existing
Linux V4L2 device interface.

This establishes a functional hardware decoder
registration and execution path.

## 5. Decoder Initialization

The initial hardware decoding phase requires
appropriate CAPTURE queue configuration.

GROTAXE MVX manages the initialization state
associated with the initial decoded format.

The implementation coordinates decoder startup
with the relevant source-change behavior.

This allows the hardware decoder to establish
the expected frame dimensions and buffer layout.

The initialization mechanism distinguishes initial
format establishment from steady-state decoding.

Correct initialization is necessary for reliable
decoded frame delivery.

## 6. Buffer Integrity

The validated MVX device can return empty CAPTURE
buffers during initialization and control behavior.

GROTAXE MVX provides targeted handling of these
returns under the relevant buffer-pool and
decoder conditions.

Empty non-terminal buffers that meet the expected
conditions are recycled rather than interpreted
as decoded video frames.

The mechanism also includes a bounded retry guard.

The resulting behavior preserves decoded frame
accounting and avoids treating an empty buffer
as successful frame delivery.

The acceptance campaign verifies the resulting
decoded output against the software reference.

## 7. Dynamic Format Management

The implementation establishes explicit management
of the initial decoder state associated with a
new format configuration.

A new relevant H.264 format epoch resets the
appropriate initialization state.

This allows CAPTURE negotiation to follow the
new decoding configuration.

The validated dynamic sequence includes:

    1280x720 -> 1920x1080 -> 1280x720

The implementation successfully processes the
tested resolution changes while preserving the
expected output byte sequence.

The tested scope does not establish arbitrary
format-switching support.

## 8. Hardware Session Lifecycle

GROTAXE MVX implements controlled hardware session
teardown and reopening for the validated dynamic
format-transition path.

The transition mechanism coordinates:

- Decoder draining.
- Queue and buffer pool state.
- Decoder task state.
- Process-local device references.
- Device closure.
- Descriptor release verification.
- Hardware session reopening.
- Initialization state restoration.

The validated session closure requires the expected
two matching device descriptors before closure
and zero matching descriptors afterward.

The implementation does not assume that incomplete
device teardown represents successful recovery.

Across the accepted functional campaign, 166
dynamic hardware session transitions are
successfully validated.

The result demonstrates controlled lifecycle
management for the tested transition sequence.

## 9. Drain and State Integrity

The project establishes correct handling of the
expected decoder drain completion flows.

The transition mechanism accepts the appropriate
successful completion states and rejects unexpected
drain outcomes.

Pending frame completion and existing input state
are considered before the transition is accepted.

A failure state prevents unsafe automatic
continuation of an unsuccessful format transition.

These mechanisms strengthen consistency between
the GStreamer decoder state and hardware session
lifecycle.

The functional validation demonstrates correct
decoded output across the accepted transitions.

## 10. Functional Correctness

The validation campaign contains 21,900
byte-exact validated frames.

These frames are evaluated through reference
comparison across successful fixed-resolution,
dynamic-resolution, stability and deployment
acceptance workloads.

| Validation achievement | Result |
|---|---:|
| Cumulative bit-exact frames | 21,900 |
| Successful dynamic session transitions | 166 |
| Full regression scenarios | 12 |
| Full regression frame count | 1,200 |
| Final package acceptance scenarios | 3 |
| Final package acceptance frames | 300 |
| Final package dynamic transitions | 2 |

The cumulative totals include repeated workloads
and deployment validation.

They do not represent unique source media frames.

The final package acceptance confirms that the
distributed product performs the validated
hardware decoding operations successfully.

The accepted output scope includes:

- H.264 Baseline.
- H.264 Main.
- H.264 High.
- Representative Main and High streams with B-frames.
- Fixed resolutions up to Full HD.
- Tested 30 and 60 FPS configurations.
- Validated HD and Full HD dynamic transitions.

The functional evidence is specific to the
evaluated media configurations.

## 11. Performance Achievements

The GROTAXE MVX benchmark campaign demonstrates
consistent improvements over the evaluated
software decoding path.

| Scenario | Software FPS | Hardware FPS | Speedup |
|---|---:|---:|---:|
| HD30 | 41.91 | 103.28 | 2.464x |
| HD60 | 55.32 | 143.39 | 2.592x |
| FHD30 | 26.49 | 93.55 | 3.532x |
| FHD60 | 31.00 | 111.44 | 3.595x |
| FHD High + B-frames | 22.44 | 90.88 | 4.049x |

All five comparative workloads demonstrate
improved decoding throughput.

The maximum measured relative speedup is
approximately 4.05x.

The highest median throughput is 143.39 FPS.

The evaluated Full HD 60 FPS workload reaches
111.44 FPS.

These measurements describe complete non-rendering
decoding pipelines on the reference platform.

They do not establish maximum physical hardware
performance or guaranteed real-time application
behavior.

## 12. CPU Offloading

Hardware decoding reduces the general-purpose
CPU execution time required for the evaluated
video processing workloads.

| Scenario | CPU time reduction |
|---|---:|
| HD30 | 70.91% |
| HD60 | 70.88% |
| FHD30 | 81.33% |
| FHD60 | 81.95% |
| FHD High + B-frames | 90.18% |

The maximum measured CPU time reduction is 90.18%.

The unweighted mean across the five scenarios
is 79.05%.

These results demonstrate effective hardware
offloading for the tested H.264 configurations.

The reduced CPU execution requirement can
create additional processing headroom for
other application tasks.

Concurrent application performance requires
independent measurement.

The CPU time reductions are not measurements
of electrical power consumption or system-wide
energy efficiency.

See [Benchmarks](BENCHMARKS.md).

## 13. Resource Recovery

The validation campaign examines hardware
resource restoration following decoding.

The accepted workloads demonstrate recovery
of the recorded CMA allocation state and
DMA-BUF inventory.

The resource validation distinguishes normal
memory-cache fluctuations from persistent
hardware allocation state.

The tested hardware sessions terminate without
observed retained DMA-BUF objects relative to
the recorded test baseline.

The evaluated resource behavior supports
controlled repeated use of the hardware
decoder under the tested conditions.

It does not establish the absence of every
possible driver memory leak.

## 14. Continuous Stability

The principal continuous stability evaluation
lasts approximately 10 minutes.

It contains 18,000 byte-exact decoded frames.

The workload combines fixed-resolution and
dynamic-resolution decoding.

The principal dynamic workload includes
140 successful hardware session transitions.

The evaluated metrics include resident memory,
file descriptors, CMA allocation state,
DMA-BUF inventory and thermal sensor readings.

The fixed-resolution workload shows no observed
change between its reported early and late
resident-memory samples.

The dynamic workload shows a 12 KiB increase
between the corresponding samples.

These observations do not establish a general
long-duration memory leak guarantee.

The measured workload completes successfully
under its applied acceptance conditions.

Detailed stability evidence is available in
[Stability](STABILITY.md).

## 15. Runtime and Deployment Engineering

GROTAXE MVX provides a standalone command-line
interface for controlled multimedia execution.

The CLI supports:

- Product identity.
- Native artifact information.
- Plugin integrity verification.
- Runtime compatibility checking.
- System diagnostics.
- Decoder inspection.
- Application execution.
- Reference-based decoding self-tests.

The runtime uses process-local GStreamer plugin
selection and a private registry.

The system-wide GStreamer plugin is not replaced.

The installation manager is implemented using
the Python standard library.

The distribution supports user-owned installation
prefixes without root execution.

The accepted installer and runtime provide:

- Package inventory validation.
- File-integrity verification.
- Installation conflict refusal.
- Duplicate installation refusal.
- Correct command entry creation.
- Application exit-status preservation.
- Clean package removal.

These mechanisms establish a controlled deployment
model rather than a collection of manual system
modifications.

## 16. Build Reproducibility

The distributed native plugin is reproducible
byte-for-byte in the validated build environment.

The corresponding source distribution contains
the exact source base, ordered patches and
native build tooling.

The native binary has the following characteristics.

| Property | Value |
|---|---|
| Architecture | RISC-V64 |
| ABI | LP64D |
| Object format | ELF64 |
| Binary size | 384,920 bytes |
| Runtime linking | Dynamic |
| Embedded RPATH | Absent |
| Embedded RUNPATH | Absent |
| Reference reproducibility | Bit-exact |

The reproduced artifact matches the distributed
native plugin through SHA-256 verification and
direct binary comparison.

The source build remains dependent on the
appropriate toolchain and development libraries.

Bit-exact reproducibility is established for
the validated native build environment.

Independent reproduction using other build
environments remains an additional evaluation
area.

## 17. Distribution Engineering

The product is distributed in two corresponding
formats.

| Distribution | Approximate size |
|---|---:|
| Compressed binary archive | 192 KiB |
| Packaged runtime disk usage | 532 KiB |
| Compressed source archive | 8 MiB |

The binary distribution contains the native
plugin and required product scripts.

It does not bundle an independent operating
system, kernel, GStreamer runtime or proprietary
device firmware.

The source distribution provides the corresponding
source code, compatibility patches, build
system and original runtime scripts.

Both archives are accompanied by integrity
checksums.

The compact distribution reflects its targeted
userspace compatibility architecture and reliance
on existing system dependencies.

## 18. System Preservation

The project is designed to avoid unrelated
system modifications.

The validated deployment does not require:

- Global GStreamer plugin replacement.
- System library replacement.
- Kernel recompilation.
- New kernel module installation.
- Device firmware replacement.
- Global device permission changes.
- CPU frequency policy changes.
- CMA configuration changes.
- Automatic shell startup modifications.

The accepted installation and removal procedures
preserve the inspected original system components.

The validation also confirms operation following
the evaluated system maintenance update and
reboot.

This demonstrates deployment persistence and
compatibility with the specific updated software
environment.

The product's process-local configuration does
not constitute kernel or hardware isolation.

Shared driver and hardware resource risks
remain applicable.

## 19. Open-source and Licensing

GROTAXE MVX uses a multi-license distribution
model.

Original GROTAXE software components are licensed
under the MIT License.

The modified GStreamer component retains its
applicable LGPL terms.

Original copyright and attribution notices are
preserved.

The corresponding source distribution includes
the functional compatibility modifications and
the required modification notices.

System libraries, device firmware and kernel
components retain their respective licenses.

The project provides a transparent source-based
implementation rather than relying solely on
an opaque binary distribution.

See [Licensing](../LICENSING.md) and
[Third-party Components](../THIRD_PARTY.md).

## 20. Engineering Significance

The project addresses the practical gap between
available hardware functionality and usable
software support.

This problem is relevant to emerging RISC-V
multimedia environments, where the underlying
processor architecture alone does not establish
accelerator interoperability.

The engineering significance of GROTAXE MVX
includes several areas.

### Hardware accessibility

The compatibility implementation enables the
validated hardware decoding path through a
widely used multimedia framework.

### Software interoperability

The project resolves specific interactions
between GStreamer device handling and the
existing hardware driver interface.

### Computational efficiency

The measured results demonstrate higher
throughput and reduced accumulated CPU
execution time.

### Reliability-oriented engineering

Functional output, buffer management and
session lifecycle are evaluated alongside
performance.

### Deployment accessibility

The binary distribution provides a compact
runtime with user-space installation and
explicit compatibility checks.

### Reproducible engineering

The corresponding source distribution supports
inspection and native artifact reconstruction
within the validated environment.

### Research value

The project documents a device-specific
multimedia compatibility solution that can
serve as a reference for additional RISC-V
hardware integration research.

Its conclusions remain bounded by the
evaluated hardware and software environment.

## 21. Achievement Summary

| Engineering area | Achievement |
|---|---|
| Native RISC-V execution | Validated |
| GStreamer V4L2 compatibility | Implemented |
| Linlon MVX hardware decoding | Validated |
| Initial CAPTURE management | Implemented |
| Empty-buffer handling | Implemented |
| Format epoch management | Implemented |
| Controlled hardware session lifecycle | Implemented |
| Drain and decoder state integrity | Implemented |
| H.264 profile testing | Validated representative streams |
| HD and Full HD decoding | Validated |
| Dynamic resolution handling | Validated |
| Functional frame integrity | 21,900 byte-exact frames |
| Dynamic session acceptance | 166 transitions |
| Maximum decoding speedup | 4.05x |
| Maximum CPU time reduction | 90.18% |
| Mean CPU time reduction | 79.05% |
| Highest median throughput | 143.39 FPS |
| Principal stability workload | 10 minutes |
| Observed hardware resource recovery | Validated |
| User-space installation | Validated |
| Process-local runtime | Validated |
| Post-reboot operation | Validated |
| Native binary reproducibility | Bit-exact |
| Corresponding source distribution | Available |
| Licensing model | MIT and applicable LGPL terms |

The achievements represent the completed v0.1.0
scope.

They do not imply universal RISC-V hardware
compatibility or unsupported multimedia features.

## 22. Conclusion

GROTAXE MVX demonstrates that targeted userspace
compatibility engineering can make existing
hardware multimedia capabilities practically
accessible on a native RISC-V Linux platform.

The implementation combines decoder correctness,
hardware session management, measurable performance
improvements and controlled deployment.

The observed results demonstrate up to 4.05x
decoding speedup and up to 90.18% CPU time
reduction across the evaluated workloads.

The cumulative functional evidence includes
21,900 byte-exact validated frames and 166
successful dynamic session transitions.

The product provides a reusable compatibility
component for the validated Linlon MVX hardware
environment and a documented reference for
additional RISC-V multimedia engineering.

The project emphasizes evidence-based optimization,
explicit compatibility boundaries, reproducible
software compilation and transparent open-source
distribution.

---

## Related Documentation

- [Product Overview](OVERVIEW.md)
- [Architecture](ARCHITECTURE.md)
- [Hardware](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Benchmarks](BENCHMARKS.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Validation](VALIDATION.md)
- [Stability](STABILITY.md)
- [Build](BUILD.md)
- [Limitations](LIMITATIONS.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
