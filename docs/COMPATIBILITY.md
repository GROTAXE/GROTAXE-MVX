# GROTAXE MVX — Compatibility

**Validated Platforms, Software Requirements and Media Configurations**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Compatibility policy](#1-compatibility-policy)
- [Status definitions](#2-status-definitions)
- [Hardware compatibility](#3-hardware-compatibility)
- [Operating system compatibility](#4-operating-system-compatibility)
- [Native binary compatibility](#5-native-binary-compatibility)
- [Runtime dependencies](#6-runtime-dependencies)
- [Hardware interface requirements](#7-hardware-interface-requirements)
- [Codec compatibility](#8-codec-compatibility)
- [Resolution and frame-rate compatibility](#9-resolution-and-frame-rate-compatibility)
- [Dynamic resolution compatibility](#10-dynamic-resolution-compatibility)
- [Buffer and memory compatibility](#11-buffer-and-memory-compatibility)
- [Application integration](#12-application-integration)
- [Installation compatibility](#13-installation-compatibility)
- [Runtime and deployment acceptance](#14-runtime-and-deployment-acceptance)
- [Compatibility verification](#15-compatibility-verification)
- [Additional platforms](#16-additional-platforms)

---

## 1. Compatibility Policy

GROTAXE MVX v0.1.0 provides a targeted
compatibility implementation for the
GStreamer V4L2 multimedia subsystem.

Its validated reference platform is
the Orange Pi RV2 with the Ky X1 SoC
and Linlon MVX hardware video decoder.

The release compatibility policy
distinguishes between:

- Verified native binary execution.
- Hardware decoder registration.
- Successful functional decoding.
- Correct decoded video output.
- Stable resource recovery.
- Application-specific integration.
- Manufacturer-advertised capabilities.

These conditions are not interchangeable.

A successful plugin inspection does
not establish full media compatibility.

A successful hardware capability
query does not establish correct
decoded output.

The validated scope is based on
actual decoding and integrity tests.

## 2. Status Definitions

| Status | Meaning |
|---|---|
| VALIDATED | Successfully tested within the stated configuration |
| CONDITIONAL | Operation depends on additional target-system requirements |
| NOT VALIDATED | No sufficient release-specific acceptance evidence |
| OUT OF SCOPE | Not implemented or claimed by this release |

A feature marked NOT VALIDATED is
not necessarily unsupported by the
underlying hardware.

It means that the project does not
provide a verified compatibility
claim for that feature.

## 3. Hardware Compatibility

| Platform or hardware configuration | Status |
|---|---|
| Orange Pi RV2, Ky X1, 8 GB | VALIDATED |
| Orange Pi RV2, 4 GB | NOT VALIDATED |
| Orange Pi RV2, 2 GB | NOT VALIDATED |
| Other SpacemiT K1-family boards | NOT VALIDATED |
| Other Linlon MVX implementations | NOT VALIDATED |
| Other RISC-V multimedia accelerators | NOT VALIDATED |
| ARM systems using the distributed binary | OUT OF SCOPE |
| x86 systems using the distributed binary | OUT OF SCOPE |

Related hardware platforms may offer
similar video processing interfaces.

Nevertheless, board-specific firmware,
driver behavior and memory configuration
can affect compatibility.

No compatibility claim is made for
another board solely because it uses
a related CPU or SoC.

## 4. Operating System Compatibility

| Software environment | Status |
|---|---|
| Ubuntu 24.04.5 LTS, riscv64 | VALIDATED |
| Linux 6.6.63-ky | VALIDATED |
| GStreamer 1.24.2 | VALIDATED |
| GNU libc 2.39 | VALIDATED |
| Other Ubuntu releases | NOT VALIDATED |
| Debian riscv64 | NOT VALIDATED |
| Armbian riscv64 | NOT VALIDATED |
| Alternative Linux kernels | NOT VALIDATED |
| musl-based distributions | NOT VALIDATED |
| Other GStreamer releases | NOT VALIDATED |

The reference runtime performs a
GStreamer version compatibility check.

The distributed plugin targets the
GStreamer 1.24.2 runtime environment.

The validated kernel provides the
MVX device interface, firmware access
and required memory infrastructure.

An alternative kernel is not considered
compatible merely because it boots
on the same board.

### Maintenance update compatibility

The validation campaign includes a
successful operating-system update
and reboot sequence.

The tested system updates included
maintenance revisions of GLIBC and
GStreamer Base packages.

The native compatibility plugin
retained its SHA-256 identity.

Hardware decoding and resource recovery
remained functional in the updated
environment.

This provides evidence for the
specific maintenance update combination
tested, rather than a general
forward-compatibility guarantee.

## 5. Native Binary Compatibility

The distributed native plugin has
the following compatibility properties.

| Property | Value |
|---|---|
| Platform | Linux |
| Architecture | riscv64 |
| ELF class | ELF64 |
| Endianness | Little-endian |
| ABI | LP64D |
| Floating-point calling convention | Double-float |
| GStreamer target | 1.24.2 |
| Binary type | Shared object |
| Native plugin name | video4linux2 |
| Decoder element | v4l2h264dec |

The artifact uses dynamic linking
against system libraries.

It does not contain a complete
independent GStreamer runtime.

The binary is not statically linked
and is not architecture-independent.

The native binary has no embedded
RPATH or RUNPATH.

Its runtime dependencies must be
available through the target system's
normal dynamic library configuration.

The validated native artifact has
a size of 384,920 bytes.

Its SHA-256 checksum is:

```text
417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40
```

The presence of compatible GLIBC
symbol versions alone is insufficient
to establish compatibility with a
different distribution.

The required GStreamer interfaces
and hardware device behavior must
also be available.

## 6. Runtime Dependencies

GROTAXE MVX relies on the existing
system multimedia environment.

### Principal shared libraries

| Library or component | Validated version |
|---|---|
| GStreamer Core | 1.24.2 |
| GStreamer Base | 1.24.2 |
| GStreamer Video | 1.24.2 |
| GStreamer Allocators | 1.24.2 |
| GLib / GObject | 2.80.0 |
| libgudev | 238 |
| libv4l2 | 1.26.1 |
| GNU libc | 2.39 |

The complete dependency and licensing
inventory is documented in
[Third-party Components](../THIRD_PARTY.md).

The listed versions describe the
validated environment.

They should not be interpreted as
independently established minimum
versions for every library.

### Runtime command dependencies

The runtime expects the relevant
system tools and interpreters,
including:

- Bash.
- GStreamer command-line utilities.
- GNU checksum and file utilities.
- Standard Linux device interfaces.
- Python 3 for installation management.

Individual diagnostic commands can
require additional inspection tools.

### GStreamer elements

The reference decoding and validation
pipelines use the following elements:

| Element | Responsibility |
|---|---|
| filesrc | Read a local encoded stream |
| h264parse | Parse H.264 input |
| v4l2h264dec | Hardware-assisted H.264 decoding |
| avdec_h264 | Software reference decoding |
| videoconvert | Reference output conversion |
| fakesink | Non-rendering benchmark output |
| filesink | Store output where required |
| fdsink | Stream decoded output for comparison |

Not every element is required by
every application.

Software decoding and conversion
components are needed for the
corresponding reference test procedures.

They are not the mechanism used
for the validated hardware decoding
operation.

## 7. Hardware Interface Requirements

The reference hardware decoding
device is:

```text
/dev/video0
```

The device must be accessible to
the user executing the runtime.

The reference driver identifier is:

```text
mvx
```

Required platform characteristics
include:

- Functional V4L2 device registration.
- Compatible memory-to-memory behavior.
- Multi-planar video buffer support.
- Accessible hardware decoder firmware.
- Functional MMAP buffer operations.
- Sufficient available device memory.
- Compatible source-change behavior.
- Working hardware session lifecycle.

The reference system provides
device access through its existing
user and device permission configuration.

GROTAXE MVX does not automatically
grant or broaden hardware access.

A successful installation does not
replace these hardware prerequisites.

### Device numbering

The validated runtime checks the
reference device path.

Arbitrary device numbering and
multi-decoder selection are not
established compatibility features.

Systems where the MVX decoder
appears under another device path
require additional compatibility
evaluation.

## 8. Codec Compatibility

### H.264 profiles

| Codec or profile | Status |
|---|---|
| H.264 Baseline | VALIDATED |
| H.264 Main | VALIDATED |
| H.264 High | VALIDATED |
| H.264 Main with B-frames | VALIDATED |
| H.264 High with B-frames | VALIDATED |
| H.264 High 10 | NOT VALIDATED |
| H.264 High 4:2:2 | NOT VALIDATED |
| H.264 High 4:4:4 | NOT VALIDATED |
| H.264 interlaced content | NOT VALIDATED |
| HEVC / H.265 | OUT OF SCOPE |
| VP8 / VP9 | OUT OF SCOPE |
| AV1 | OUT OF SCOPE |
| Other video codecs | OUT OF SCOPE |
| Hardware video encoding | OUT OF SCOPE |

The validated H.264 stream set
contains 8-bit video configurations
with NV12 decoded output.

The presence of a profile in the
GStreamer decoder's advertised
capabilities is not sufficient
evidence of validated support.

Exhaustive profile-level, bitrate,
reference-frame and stream-structure
conformance testing is outside the
completed validation scope.

### Input representation

The validated H.264 decoder input is:

```text
video/x-h264
stream-format=byte-stream
alignment=au
```

The project uses the GStreamer
H.264 parser to prepare the
encoded input representation.

Other H.264 input representations,
such as AVC-formatted container
streams, may require parsing and
conversion before the validated
decoder input configuration is
established.

Container-level compatibility must
be evaluated separately.

### Decoded output

The validated decoded output is:

```text
video/x-raw
format=NV12
```

Other decoded pixel formats are
not established release capabilities.

Downstream GStreamer elements may
perform further format conversion.

Such conversion is distinct from
the validated native decoder output.

## 9. Resolution and Frame-Rate Compatibility

The validation campaign includes
fixed-resolution decoding tests,
profile-specific tests and
comparative throughput measurements.

### Validated fixed-resolution scenarios

| Resolution | Input frame rate | Status |
|---|---:|---|
| 640 x 384 | 30 FPS | VALIDATED |
| 1280 x 720 | 30 FPS | VALIDATED |
| 1280 x 720 | 60 FPS | VALIDATED |
| 1920 x 1080 | 30 FPS | VALIDATED |
| 1920 x 1080 | 60 FPS | VALIDATED |

The reference regression workloads
include the following configurations:

| Configuration | Reference frames |
|---|---:|
| 640x384 Baseline | 60 |
| 720p30 Baseline | 60 |
| 720p60 Baseline | 120 |
| 1080p30 Baseline | 60 |
| 1080p60 Baseline | 120 |
| 720p30 Main, I/P frames | 60 |
| 720p30 High with B-frames | 60 |
| 720p30 Main with B-frames | 60 |
| 1080p30 High with B-frames | 60 |

These workloads establish a tested
subset of valid H.264 configurations.

They do not represent every possible
combination of resolution, profile,
level, frame rate or bitrate.

### Untested resolutions

| Configuration | Status |
|---|---|
| 2560 x 1440 | NOT VALIDATED |
| 3840 x 2160 | NOT VALIDATED |
| 4096 x 2160 | NOT VALIDATED |
| Higher resolutions | NOT VALIDATED |
| Arbitrary non-standard dimensions | NOT VALIDATED |

The validated Full HD scenarios
demonstrate successful decoding
and byte-for-byte reference
output matching.

Measured throughput is documented
separately in [Benchmarks](BENCHMARKS.md).

A successful input frame-rate test
does not establish real-time rendering,
display synchronization or end-to-end
application latency.

## 10. Dynamic Resolution Compatibility

The validated dynamic H.264 stream
contains successive resolution
configurations:

```text
1280x720 -> 1920x1080 -> 1280x720
```

The reference dynamic workload
contains:

| Segment | Resolution | Frames |
|---|---|---:|
| 1 | 1280x720 | 60 |
| 2 | 1920x1080 | 60 |
| 3 | 1280x720 | 60 |
| Total | Three segments | 180 |

The decoder must preserve correct
frame output across two hardware
session transitions.

### Dynamic transition requirements

The validated compatibility path
checks:

- Completion of the active decoding session.
- Correct drain flow handling.
- Preservation of pending frame integrity.
- Appropriate buffer pool teardown.
- Device descriptor release.
- Controlled hardware session reopening.
- CAPTURE queue reconfiguration.
- Continued decoding under the new format.

The validation campaign includes
166 successful dynamic transitions
across accepted sessions.

This total includes repeated
transitions within stability
and functional workloads.

The release does not claim
exhaustive support for arbitrary
resolution changes or simultaneous
changes to other stream properties.

## 11. Buffer and Memory Compatibility

The validated memory configuration
uses MMAP on the V4L2 OUTPUT
and CAPTURE queues.

| Memory operation | Status |
|---|---|
| OUTPUT MMAP | VALIDATED |
| CAPTURE MMAP | VALIDATED |
| Multi-planar CAPTURE | VALIDATED |
| NV12 decoded output | VALIDATED |
| CMA resource recovery | VALIDATED |
| DMA-BUF inventory recovery | VALIDATED |
| USERPTR memory mode | NOT VALIDATED |
| DMA-BUF import | NOT VALIDATED |
| DMA-BUF export pipelines | NOT VALIDATED |
| End-to-end zero-copy | NOT VALIDATED |

The reference system provides
384 MiB of configured CMA memory.

The CLI self-test uses a conservative
available-CMA precondition of
163,840 kB, equivalent to 160 MiB.

This is a validation safeguard.

It is not a measured universal
minimum memory requirement for
every decoding workload.

Actual memory requirements depend
on stream format, buffer layout,
queue depth and system activity.

The available CMA memory reported
by Linux can fluctuate even when
the decoder is not running.

The validation approach therefore
also examines named CMA-area
allocation state and DMA-BUF
resource inventories.

## 12. Application Integration

GROTAXE MVX integrates into
applications using a compatible
GStreamer runtime.

The intended integration mechanism
is the process-local environment
prepared by the GROTAXE MVX CLI.

### Reference integration pattern

```bash
grotaxe-mvx run -- \
    gst-launch-1.0 \
    filesrc location=sample.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12 \
    ! fakesink sync=false
```

This configuration explicitly
selects the validated hardware
decoder and memory modes.

### Integration matrix

| Application or workload | Status |
|---|---|
| Explicit GStreamer decoding pipeline | VALIDATED |
| Synthetic H.264 elementary streams | VALIDATED |
| GStreamer software-reference comparison | VALIDATED |
| Non-rendering decoding benchmark | VALIDATED |
| CLI application execution environment | VALIDATED |
| Automatic decoder selection | CONDITIONAL |
| Custom GStreamer applications | CONDITIONAL |
| Video playback applications | NOT VALIDATED |
| Live RTSP video applications | NOT VALIDATED |
| Camera monitoring applications | NOT VALIDATED |
| Browser video playback | NOT VALIDATED |
| Containerized hardware decoding | NOT VALIDATED |
| Concurrent decoding pipelines | NOT VALIDATED |
| Standalone FFmpeg acceleration | OUT OF SCOPE |

A compatible application must
respect the selected GStreamer
runtime and device requirements.

The project does not guarantee
automatic hardware selection by
every multimedia framework or
application.

The CLI does not modify FFmpeg,
browser multimedia engines or
applications that do not use
the configured GStreamer path.

## 13. Installation Compatibility

The runtime supports installation
into a suitable user-owned prefix.

The standard installation prefix is:

```text
$HOME/.local
```

The product also supports explicit
installation prefixes.

### Validated installation behavior

| Operation | Status |
|---|---|
| Installation into protected custom prefix | VALIDATED |
| Duplicate installation rejection | VALIDATED |
| Package inventory verification | VALIDATED |
| Modified package rejection | VALIDATED |
| Correct CLI command entry | VALIDATED |
| Clean uninstallation | VALIDATED |
| Unrelated file preservation | VALIDATED |
| Existing system plugin preservation | VALIDATED |
| Automatic system-wide installation | OUT OF SCOPE |

Existing prefix directories must
meet the installation manager's
ownership and permission checks.

Group-writable or world-writable
installation directories are not
accepted.

The reference deployment uses
a dedicated protected user prefix.

The default prefix on an arbitrary
system remains conditional on its
existing ownership and permissions.

The product does not automatically
modify unrelated directories to
make installation possible.

## 14. Runtime and Deployment Acceptance

The validation campaign includes:

| Test area | Result |
|---|---|
| Native RISC-V binary loading | PASS |
| Plugin integrity verification | PASS |
| Runtime compatibility checks | PASS |
| Hardware decoder registration | PASS |
| Process-local plugin selection | PASS |
| Cold registry initialization | PASS |
| Warm registry reuse | PASS |
| Application exit-status preservation | PASS |
| Runtime without development SDK | PASS |
| Installation persistence after reboot | PASS |
| Decoding following system maintenance update | PASS |
| Final package installation | PASS |
| Final package hardware self-test | PASS |
| Final package uninstallation | PASS |
| Original system component integrity | PASS |

The final distribution acceptance
contains 300 byte-exact validated
decoded frames across three
hardware decoding scenarios.

These include a fixed-resolution
Baseline stream, a Full HD High
Profile stream with B-frames
and a dynamic-resolution stream.

The final distribution tests
confirm two dynamic session
transitions.

The complete validation campaign
contains 21,900 byte-exact validated
frames across accepted sessions.

See [Validation](VALIDATION.md)
for the corresponding test scope.

## 15. Compatibility Verification

A target system should be evaluated
before attempting hardware decoding.

### Step 1: Identify the platform

```bash
uname -m
uname -r
cat /etc/os-release
gst-inspect-1.0 --version
```

### Step 2: Inspect hardware availability

```bash
ls -l /dev/video0
cat /sys/class/video4linux/video0/name
```

### Step 3: Verify the installed runtime

```bash
grotaxe-mvx verify
grotaxe-mvx check
grotaxe-mvx doctor
```

### Step 4: Perform functional validation

Using a known H.264 elementary
stream and its matching NV12
reference:

```bash
grotaxe-mvx self-test sample.h264 reference.nv12
```

The reference data must be
generated from the same encoded
stream.

The self-test must produce the
expected output bytes.

A successful self-test establishes
functional compatibility for the
specific supplied test stream.

The CLI self-test is a bounded
validation operation, not a
general-purpose playback command.

### Step 5: Validate the actual application

Application-specific acceptance
should examine:

- Decoder selection.
- Negotiated media capabilities.
- Decoded frame correctness.
- CPU workload.
- Buffer and memory behavior.
- Hardware resource availability.
- Relevant kernel messages.
- Recovery after application exit.

The product should not be
considered compatible with an
untested application solely
because its generic hardware
self-test succeeds.

## 16. Additional Platforms

Additional hardware support
requires separate validation.

A recommended evaluation process
includes:

1. Verify native CPU and ABI compatibility.
2. Identify the V4L2 decoder driver.
3. Inspect the available hardware firmware.
4. Evaluate device capability enumeration.
5. Confirm decoder factory registration.
6. Test a known fixed-resolution H.264 stream.
7. Compare decoded output against a reference.
8. Test the required stream profiles.
9. Evaluate dynamic resolution behavior.
10. Verify hardware resource recovery.
11. Evaluate runtime and installation isolation.
12. Perform workload-specific stability testing.

Hardware-specific conclusions must
identify the board, SoC, kernel,
driver and GStreamer environment.

The project's validated compatibility
scope should only be extended when
appropriate evidence is available.

---

## Related Documentation

- [Product Overview](OVERVIEW.md)
- [Architecture](ARCHITECTURE.md)
- [Hardware Reference](HARDWARE.md)
- [Installation](INSTALLATION.md)
- [Usage](USAGE.md)
- [Validation](VALIDATION.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Limitations](LIMITATIONS.md)
- [Troubleshooting](TROUBLESHOOTING.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed
under the MIT License.
