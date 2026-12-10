# GROTAXE MVX — Scope and Limitations

**Release Boundaries and Engineering Constraints**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Release scope](#1-release-scope)
- [Hardware limitations](#2-hardware-limitations)
- [Software compatibility limitations](#3-software-compatibility-limitations)
- [Codec limitations](#4-codec-limitations)
- [Resolution and stream limitations](#5-resolution-and-stream-limitations)
- [Memory and buffer limitations](#6-memory-and-buffer-limitations)
- [Dynamic resolution limitations](#7-dynamic-resolution-limitations)
- [Concurrency and application limitations](#8-concurrency-and-application-limitations)
- [Performance interpretation](#9-performance-interpretation)
- [Stability and reliability limitations](#10-stability-and-reliability-limitations)
- [Installation limitations](#11-installation-limitations)
- [Security and isolation limitations](#12-security-and-isolation-limitations)
- [Firmware and kernel limitations](#13-firmware-and-kernel-limitations)
- [Reproducibility limitations](#14-reproducibility-limitations)
- [Validation limitations](#15-validation-limitations)
- [Responsible deployment](#16-responsible-deployment)
- [Potential research directions](#17-potential-research-directions)

---

## 1. Release Scope

GROTAXE MVX v0.1.0 provides a
targeted userspace compatibility
layer for the validated Linlon MVX
hardware video decoder.

The established scope includes:

- Native Linux riscv64 execution.
- GStreamer 1.24.2 integration.
- H.264 hardware decoding.
- NV12 decoded output.
- V4L2 MMAP buffer operation.
- Validated fixed-resolution workloads.
- Validated dynamic resolution transitions.
- Controlled hardware session lifecycle.
- Process-local plugin selection.
- User-space installation and removal.
- Native binary integrity verification.
- Reproducible native compilation.

The product is not a universal
multimedia driver package.

This document distinguishes between
implemented functionality and
capabilities that require additional
research or validation.

## 2. Hardware Limitations

The validated hardware platform is
the Orange Pi RV2 with Ky X1 SoC
and 8 GB of LPDDR4X memory.

Other boards and memory variants
have not been included in the
release acceptance campaign.

Related hardware devices may use
different firmware, kernel drivers
or hardware session behavior.

A shared instruction set does not
guarantee equivalent peripheral
interfaces.

The distributed binary requires
a compatible native RISC-V64
execution environment.

ARM and x86 hardware are outside
the validated binary compatibility
scope.

The project does not claim hardware
acceleration support for every
RISC-V system.

## 3. Software Compatibility Limitations

The reference environment uses:

- Ubuntu 24.04.5 LTS.
- Linux 6.6.63-ky.
- GStreamer 1.24.2.
- GNU libc 2.39.

Other software configurations
require separate validation.

The distributed plugin depends on
the target system's dynamic
library environment.

GROTAXE MVX does not provide a
complete standalone replacement
for GStreamer.

The runtime enforces its supported
GStreamer version check.

Bypassing this check is not an
established compatibility procedure.

Future distribution, kernel and
multimedia framework updates may
alter device behavior or binary
compatibility.

Successful operation after the
specific system maintenance update
included in the validation campaign
does not guarantee compatibility
with every future update.

## 4. Codec Limitations

The release implements a validated
H.264 decoding compatibility path.

The validated profile set includes:

- Baseline.
- Main.
- High.
- Main with B-frames.
- High with B-frames.

The release does not establish
exhaustive H.264 conformance.

The following capabilities are
not validated or are outside scope:

| Capability | Status |
|---|---|
| H.264 High 10 | NOT VALIDATED |
| Higher chroma sampling formats | NOT VALIDATED |
| Interlaced video | NOT VALIDATED |
| Arbitrary H.264 profile-level combinations | NOT VALIDATED |
| HEVC decoding | OUT OF SCOPE |
| VP8 and VP9 decoding | OUT OF SCOPE |
| AV1 decoding | OUT OF SCOPE |
| Hardware video encoding | OUT OF SCOPE |
| JPEG acceleration | OUT OF SCOPE |
| GPU-based multimedia acceleration | OUT OF SCOPE |
| AI-assisted video processing | OUT OF SCOPE |

The physical hardware may advertise
capabilities beyond this list.

Manufacturer specifications and
decoder pad templates must not be
treated as validated release
capabilities.

## 5. Resolution and Stream Limitations

The tested fixed-resolution
workloads include resolutions
from 640x384 to 1920x1080.

The evaluated frame-rate scenarios
include 30 and 60 FPS.

The project does not establish
a maximum hardware decoder resolution.

In particular, it does not claim
validated 4K decoding.

The highest validated resolution
is not necessarily the physical
maximum supported by the decoder.

Stream characteristics can influence
decoder behavior, including:

- Bitrate.
- Reference-frame structure.
- Group-of-pictures configuration.
- Slice organization.
- Profile and level.
- Frame reordering.
- Encoded stream integrity.
- Parameter-set changes.
- Buffer requirements.

The release validation covers
specific representative streams.

It is not a complete codec
conformance test suite.

### Input and output formats

The validated decoder input uses
H.264 byte-stream access units.

The validated output format is NV12.

Additional demultiplexing, parsing,
conversion or rendering stages
may be required by a particular
application.

Container formats such as MP4,
MKV or transport streams are
separate integration concerns.

A valid elementary-stream test
does not establish compatibility
with every container format.

## 6. Memory and Buffer Limitations

The validated decoding path uses
MMAP for both V4L2 queues.

Other memory-sharing modes are not
established release capabilities.

The product does not claim:

- End-to-end zero-copy decoding.
- Validated DMA-BUF import pipelines.
- Validated DMA-BUF export pipelines.
- Universal USERPTR compatibility.
- GPU and VPU zero-copy interoperability.

The compatibility implementation
relies on the kernel driver's
memory-management behavior.

Available CMA memory can be
affected by unrelated applications
and general system activity.

The reference system provides
384 MiB of configured CMA memory.

This does not establish a universal
minimum or recommended CMA size.

The available-CMA check used by
the CLI self-test is a conservative
test precondition.

The product does not automatically
modify CMA allocation settings.

### Resource recovery claims

The accepted tests demonstrate
restoration of the observed CMA
allocation state and DMA-BUF
inventory after the corresponding
workloads.

These measurements provide
evidence of resource recovery
within the tested conditions.

They do not prove the absence of
all possible memory leaks,
fragmentation issues or driver
resource defects.

Different workloads may exercise
additional kernel and userspace
paths.

## 7. Dynamic Resolution Limitations

The validated dynamic-resolution
sequence is:

```text
1280x720 -> 1920x1080 -> 1280x720
```

The implementation coordinates
format epochs, CAPTURE initialization,
decoder draining and hardware
session reopening.

This establishes controlled
dynamic resolution handling for
the validated transition sequence.

The release does not claim
exhaustive dynamic reconfiguration
support for:

- Arbitrary resolution combinations.
- Dynamic bit-depth changes.
- Dynamic chroma-format changes.
- Arbitrary codec parameter changes.
- Seamless switching between codecs.
- Simultaneous profile and resolution changes.
- Application-driven decoder replacement.
- Complex seek and flush sequences.

Session transitions involve
hardware teardown and reinitialization.

They are not represented as
guaranteed gapless real-time
playback transitions.

The tested workloads establish
correct decoded byte output.

They do not establish a universal
transition latency or uninterrupted
display presentation.

## 8. Concurrency and Application Limitations

The validated hardware workloads
use controlled single-pipeline
decoding sessions.

Concurrent use of the hardware
decoder by multiple independent
applications is not validated.

The project does not provide
a global hardware scheduler,
resource reservation service
or multi-client arbitration layer.

Applications using the same
hardware device may compete for
driver resources and contiguous
memory.

Process-local GStreamer integration
does not eliminate this shared
hardware dependency.

### Application compatibility

GROTAXE MVX does not guarantee
automatic hardware acceleration
for every GStreamer application.

Applications can use their own:

- Decoder selection policies.
- Plugin search paths.
- Multimedia registries.
- Pipeline capabilities.
- Memory-sharing modes.
- Sandbox restrictions.
- Runtime libraries.

The validated integration approach
uses the configured CLI environment
and explicit hardware decoder
selection.

Specific desktop players,
streaming applications, browser
engines, monitoring platforms
and containerized services require
additional integration testing.

The product does not modify
standalone FFmpeg installations
or unrelated multimedia frameworks.

## 9. Performance Interpretation

The reported performance results
are based on comparative decoding
measurements on the reference
hardware platform.

The measurements compare complete
software and hardware decoding
pipelines producing NV12 output.

The benchmark configuration uses
a non-rendering output sink.

Decoded raw frames are not written
to disk during the performance
measurement runs.

### Maximum results

The measured maximum speedup of
4.05x refers to the best scenario
within the evaluated benchmark set.

The measured maximum CPU time
reduction of 90.18 percent also
refers to a specific evaluated
workload.

These values are not guaranteed
for every input stream.

### Average results

The reported mean CPU time reduction
of 79.05 percent is the unweighted
arithmetic mean of the five
scenario-level reductions.

It is not a workload-weighted
system-wide average.

### CPU time and CPU utilization

Accumulated CPU time measures
processor execution time consumed
by the measured workload.

It differs from instantaneous
CPU utilization.

A hardware decoder can substantially
reduce accumulated CPU time while
the application still uses CPU
resources for parsing, buffer
management and pipeline operation.

The reported reduction must not
be interpreted as:

- An equivalent reduction in whole-system CPU usage.
- An equivalent reduction in electrical power.
- An equivalent reduction in energy consumption.
- A guaranteed increase in battery life.
- Complete elimination of CPU involvement.

### Decoding throughput

The reported FPS values measure
decoding pipeline throughput.

They do not represent:

- Display refresh rate.
- Guaranteed playback FPS.
- Network streaming throughput.
- Camera capture throughput.
- End-to-end display latency.
- Maximum physical VPU throughput.

Measurements include the relevant
userspace pipeline overhead.

Different operating conditions may
produce different performance.

See [Benchmarks](BENCHMARKS.md)
and [Test Methodology](TEST_METHODOLOGY.md).

## 10. Stability and Reliability Limitations

The principal continuous stability
evaluation lasts approximately
10 minutes.

It includes a fixed-resolution
workload and a dynamic-resolution
workload.

The validation evaluates:

- Decoded frame correctness.
- Process resident memory.
- File descriptor behavior.
- CMA allocation state.
- DMA-BUF inventory.
- Dynamic session transitions.
- CPU-cluster temperature readings.
- Relevant kernel messages.

The measured stability conditions
do not establish:

- Multi-hour reliability.
- Multi-day reliability.
- Continuous production service availability.
- Concurrent decoder reliability.
- Recovery from every hardware failure.
- Robustness against arbitrary malformed streams.

The project does not provide
a certified reliability or
availability guarantee.

### Thermal interpretation

The benchmark and stability
measurements use different cooling
and execution conditions.

Their recorded temperatures
are workload-specific observations.

The test thermal guard is a
software precondition, not a
certified hardware safety limit.

Actual device thermal behavior
depends on its enclosure, ambient
temperature, cooling and workload.

## 11. Installation Limitations

The installation manager is
designed for user-space deployment.

The product does not provide
automatic system-wide installation.

The installer requires a suitable
user-owned installation prefix.

The prefix and relevant destination
directories must satisfy the
ownership and permission checks.

The installer refuses conflicting
installation destinations.

An existing installation is not
silently overwritten.

The product does not provide
an automatic in-place upgrade
or migration mechanism.

### Default installation prefix

The standard prefix is:

```text
$HOME/.local
```

Its availability is conditional
on the existing directory
ownership and permissions.

A protected custom prefix is
supported when the standard
prefix is unsuitable.

The reference deployment uses
a dedicated user-owned prefix.

The product does not automatically
modify the permissions of
unrelated user directories.

### Package integrity

The installer checks the expected
package inventory and integrity
manifest.

Modified or incomplete packages
may be rejected.

The uninstaller also verifies
the installed package structure.

Manual modification of installed
files can prevent automatic
uninstallation.

The product does not automatically
remove user registry cache files
during package removal.

## 12. Security and Isolation Limitations

GROTAXE MVX provides process-local
multimedia runtime configuration.

The modified plugin is stored
separately from the original
system GStreamer installation.

The CLI prepares a dedicated
plugin selection environment
and private registry.

This mechanism is not equivalent
to an operating-system sandbox.

It does not provide:

- Kernel isolation.
- Hardware virtualization.
- Mandatory access-control isolation.
- Container-level security.
- Protection against all malicious media.
- Protection against all driver vulnerabilities.

The launched application retains
the permissions of the executing
user.

The hardware decoder and its
kernel driver remain shared
system resources.

A defect in the kernel driver
can affect the wider system
despite process-local plugin
selection.

### Integrity versus authentication

The product uses SHA-256
integrity verification.

Checksums verify content against
expected digest values.

They do not independently establish
publisher identity or release
authenticity.

The v0.1.0 distribution does not
claim a digitally signed release
chain.

Users should obtain the archives
and their checksums through
a trusted distribution location.

For security-related guidance,
see [Security](../SECURITY.md).

## 13. Firmware and Kernel Limitations

The compatibility implementation
operates in userspace.

It relies on the existing hardware
firmware and Linux kernel driver.

The release does not:

- Patch the kernel.
- Replace the MVX kernel driver.
- Modify device-tree configuration.
- Install or replace firmware.
- Change CPU frequency policies.
- Change global memory configuration.
- Configure device permissions automatically.

The product cannot make an
unavailable hardware decoder
functional solely through
userspace plugin installation.

Missing firmware, unsupported
driver interfaces and insufficient
device access remain target-system
configuration concerns.

GROTAXE MVX does not redistribute
the proprietary hardware firmware.

Platform firmware and kernel
components retain their original
licensing and distribution terms.

## 14. Reproducibility Limitations

The native GROTAXE MVX plugin
has been reproduced byte-for-byte
from its corresponding source
distribution within the validated
native build environment.

The source distribution contains
the exact source base, patch
series and build system.

Bit-exact reproducibility depends
on relevant build conditions,
including:

- Compiler version.
- Linker version.
- Development header versions.
- Library versions.
- Meson configuration.
- Source package revision.
- Compilation and linking options.

A different build environment
may produce a functionally similar
but byte-different artifact.

Such a result does not automatically
establish a functional defect.

However, a differing artifact
does not satisfy the reference
binary reproducibility criterion.

Independent functional acceptance
would be required before treating
a different artifact as equivalent
for deployment purposes.

The project does not claim
bit-exact reproducibility of
compressed distribution archive
metadata.

The documented reproducibility
claim concerns the native ELF
plugin.

## 15. Validation Limitations

The release validation campaign
includes a cumulative total of
21,900 byte-exact decoded frames.

It also includes 166 successful
dynamic hardware session
transitions.

These totals combine successful
validation sessions and repeated
test workloads.

They do not represent:

- 21,900 unique input frames.
- 166 distinct transition types.
- A single continuous test of all frames.
- Exhaustive codec conformance.
- Complete driver state coverage.

The final packaged distribution
acceptance includes a separate
three-scenario, 300-frame hardware
test with two dynamic transitions.

Performance measurement runs
and decoded-output integrity
tests use different measurement
procedures.

Frame-count verification during
throughput benchmarking is
distinct from byte-for-byte
decoded reference comparison.

### Reference output comparison

Functional validation compares
hardware-decoded NV12 data
against software-generated
reference output.

The reference comparison establishes
matching output bytes for the
specific test stream.

It does not independently establish
complete mathematical or standards
conformance for all possible media.

### Security testing

The project includes integrity
and privacy-oriented release
checks.

These checks do not constitute
a comprehensive vulnerability
assessment, penetration test
or formal security verification.

No general security certification
is claimed.

## 16. Responsible Deployment

Before using GROTAXE MVX for
a new application or platform,
the operator should establish
the necessary compatibility.

Recommended acceptance includes:

1. Identify the target hardware.
2. Verify the software environment.
3. Confirm device access.
4. Verify package integrity.
5. Run the compatibility diagnostics.
6. Test representative input streams.
7. Verify decoded frame correctness.
8. Evaluate memory and resource recovery.
9. Check workload-specific performance.
10. Evaluate application stability.

Applications with continuous
operation or availability
requirements should perform
additional extended testing.

Deployments should account for
shared hardware resources,
kernel behavior and system
maintenance changes.

The original system multimedia
environment should remain
available independently of the
configured compatibility path.

## 17. Potential Research Directions

The project architecture provides
a foundation for further
multimedia compatibility research.

Possible research areas include:

- Additional RISC-V hardware platforms.
- Additional MVX driver implementations.
- Extended H.264 conformance coverage.
- HEVC hardware decoder compatibility.
- Hardware encoding integration.
- DMA-BUF memory-sharing evaluation.
- Zero-copy multimedia pipelines.
- Concurrent hardware decoder sessions.
- Extended reliability measurements.
- Application-specific integration.
- Native GStreamer version portability.
- Energy consumption measurements.
- Independent build-environment reproduction.

These areas describe potential
engineering investigations.

They are not implemented
v0.1.0 features or commitments
to future release functionality.

Additional capabilities require
appropriate hardware-specific
engineering and validation.

---

## Related Documentation

- [Product Overview](OVERVIEW.md)
- [Architecture](ARCHITECTURE.md)
- [Hardware Reference](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Benchmarks](BENCHMARKS.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Validation](VALIDATION.md)
- [Stability](STABILITY.md)
- [Troubleshooting](TROUBLESHOOTING.md)
- [Security](../SECURITY.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed
under the MIT License.
