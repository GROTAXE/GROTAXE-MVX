# GROTAXE MVX — Engineering Validation

**Functional Correctness, Regression Acceptance and Deployment Verification**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Validation objectives](#1-validation-objectives)
- [Validation summary](#2-validation-summary)
- [Reference environment](#3-reference-environment)
- [Acceptance architecture](#4-acceptance-architecture)
- [Native binary verification](#5-native-binary-verification)
- [Runtime compatibility](#6-runtime-compatibility)
- [Functional output integrity](#7-functional-output-integrity)
- [Fixed-resolution validation](#8-fixed-resolution-validation)
- [H.264 profile validation](#9-h264-profile-validation)
- [Full regression matrix](#10-full-regression-matrix)
- [Dynamic resolution validation](#11-dynamic-resolution-validation)
- [Buffer and frame integrity](#12-buffer-and-frame-integrity)
- [Drain completion](#13-drain-completion)
- [Hardware session lifecycle](#14-hardware-session-lifecycle)
- [Continuous stability acceptance](#15-continuous-stability-acceptance)
- [Hardware resource recovery](#16-hardware-resource-recovery)
- [Runtime isolation acceptance](#17-runtime-isolation-acceptance)
- [Installer acceptance](#18-installer-acceptance)
- [Negative installation testing](#19-negative-installation-testing)
- [Post-reboot acceptance](#20-post-reboot-acceptance)
- [Final distribution acceptance](#21-final-distribution-acceptance)
- [Reproducible build acceptance](#22-reproducible-build-acceptance)
- [Cumulative validation accounting](#23-cumulative-validation-accounting)
- [Performance validation boundaries](#24-performance-validation-boundaries)
- [System integrity preservation](#25-system-integrity-preservation)
- [Public evidence](#26-public-evidence)
- [Release acceptance conclusion](#27-release-acceptance-conclusion)

---

## 1. Validation Objectives

GROTAXE MVX provides a targeted hardware decoder
compatibility implementation for the GStreamer
Video4Linux2 subsystem on native RISC-V Linux.

The validation campaign evaluates whether the
compatibility implementation provides correct,
repeatable and operationally controlled H.264
hardware decoding.

Hardware decoder registration alone is insufficient
for functional acceptance.

A successfully executed decoding pipeline must
also produce the expected decoded video output.

The validation objectives include:

- Native RISC-V binary execution.
- Correct GStreamer plugin selection.
- Hardware decoder registration.
- Exact decoded video output.
- Correct frame accounting.
- Validated H.264 profile coverage.
- Fixed and dynamic resolution processing.
- Controlled hardware session transitions.
- Hardware resource recovery.
- Runtime and installation integrity.
- Operation following a system maintenance update.
- Persistence following reboot.
- Native binary reproducibility.

The project evaluates these properties through
complementary functional, regression, stability
and deployment tests.

## 2. Validation Summary

| Validation metric | Result |
|---|---:|
| Cumulative bit-exact decoded frames | 21,900 |
| Successful dynamic session transitions | 166 |
| Successful frame-exact test sessions | 37 |
| Full regression scenarios | 12 / 12 |
| Full regression frames | 1,200 / 1,200 |
| Principal stability workload | 600.030 seconds |
| Principal stability frames | 18,000 |
| Principal stability transitions | 140 |
| Final distribution acceptance | 3 / 3 |
| Final distribution frames | 300 / 300 |
| Final distribution transitions | 2 / 2 |
| Post-reboot functional acceptance | PASS |
| Installation and removal | PASS |
| Native binary reproducibility | Bit-exact |
| Observed hardware resource recovery | PASS |

The cumulative totals combine successful functional
validation sessions using the accepted decoder
implementation and its deployment configurations.

Repeated tests of the same encoded input contribute
to the cumulative execution totals.

The results do not represent 21,900 unique source
frames or 166 distinct transition types.

The final distribution acceptance is included in
the cumulative functional totals.

Comparative performance benchmarks are accounted
for separately.

## 3. Reference Environment

| Component | Validated configuration |
|---|---|
| Hardware platform | Orange Pi RV2 |
| Processor | Ky X1 |
| CPU architecture | RISC-V64 |
| CPU cores | 8 |
| CPU frequency | 1.6 GHz |
| System memory | 8 GB |
| Configured CMA | 384 MiB |
| Hardware decoder | Linlon MVX |
| Kernel driver | mvx |
| Reference device | /dev/video0 |
| Operating system | Ubuntu 24.04.5 LTS |
| Kernel | 6.6.63-ky |
| GStreamer | 1.24.2 |
| Native ABI | LP64D |
| Codec | H.264 |
| Decoded output | NV12 |
| Validated memory mode | MMAP |

The reference configuration uses the existing
kernel driver, hardware firmware and system
multimedia environment.

GROTAXE MVX provides the userspace compatibility
implementation and runtime selection mechanism.

The validation does not establish universal
compatibility with other RISC-V platforms.

See [Hardware](HARDWARE.md) and
[Compatibility](COMPATIBILITY.md).

## 4. Acceptance Architecture

The acceptance process distinguishes the
verification of native software, hardware
availability, functional output and deployment.

```mermaid
flowchart TD
    A["Native artifact verification"]
    B["Runtime and device compatibility"]
    C["Hardware decoder registration"]
    D["Fixed-resolution output validation"]
    E["Dynamic-resolution output validation"]
    F["Resource and kernel checks"]
    G["Regression acceptance"]
    H["Stability acceptance"]
    I["Deployment acceptance"]
    J["Release acceptance"]

    A --> B --> C --> D --> E --> F
    F --> G
    G --> H
    G --> I
    H --> J
    I --> J
```

This diagram represents the relationship between
validation areas, rather than a complete
chronological record of test execution.

Each mandatory acceptance condition must be
satisfied for the corresponding test.

An execution that does not meet its prerequisites
is not counted as a successful decoding test.

## 5. Native Binary Verification

The native compatibility component is distributed as:

    libgstvideo4linux2.so

Its validated characteristics are:

| Property | Result |
|---|---|
| ELF class | ELF64 |
| Architecture | RISC-V |
| Endianness | Little-endian |
| ABI | LP64D |
| Object type | Dynamically linked shared object |
| Compressed instruction support | RVC |
| Native artifact size | 384,920 bytes |
| Embedded RPATH | Absent |
| Embedded RUNPATH | Absent |
| Unresolved dynamic dependencies | None observed |

The distributed native plugin SHA-256 digest is:

```text
417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40
```

The reference ELF Build ID is:

```text
dc3ee1528fea9097e2034ea586ec9d74d4949618
```

The artifact is verified through ELF inspection,
dynamic dependency inspection and SHA-256 comparison.

Successful native binary loading is a prerequisite
for runtime and functional acceptance.

It does not independently establish correct
hardware decoding.

## 6. Runtime Compatibility

The runtime acceptance verifies the selected
GStreamer environment.

The expected hardware decoder factory is:

    v4l2h264dec

The validated factory rank is Primary + 1,
corresponding to 257.

| Runtime property | Acceptance result |
|---|---|
| Native Linux riscv64 | PASS |
| GStreamer 1.24.2 | PASS |
| Reference device availability | PASS |
| Device access | PASS |
| Native plugin integrity | PASS |
| Hardware decoder registration | PASS |
| Correct installed plugin selection | PASS |
| Private registry initialization | PASS |
| Existing registry reuse | PASS |
| Application exit-status preservation | PASS |

The runtime checks that the registered decoder
resolves to the intended compatibility plugin.

The original system plugin remains available
outside the configured environment.

The validation also confirms operation without
the native build SDK being required at runtime.

## 7. Functional Output Integrity

The functional validation compares hardware
decoded NV12 output against a software-generated
reference.

The reference decoding path uses:

    avdec_h264 -> videoconvert -> NV12

The hardware decoding path uses:

    v4l2h264dec -> NV12

The same encoded H.264 input is supplied to
both decoding paths.

The hardware pipeline uses the validated MMAP
memory modes on the OUTPUT and CAPTURE queues.

Functional acceptance requires byte-for-byte
equality of the decoded output.

The acceptance process checks:

- Successful decoding completion.
- Expected output length.
- Correct frame sequence.
- Exact decoded byte content.
- Absence of unexpected trailing output.
- Relevant hardware resource recovery.
- Absence of disqualifying kernel errors.

Matching file size or frame count alone is
not sufficient for bit-exact acceptance.

### Reference comparison

For stored output files:

```bash
sha256sum reference.nv12 hardware.nv12
cmp reference.nv12 hardware.nv12
```

A successful comparison confirms that the
decoded byte sequences are identical.

The reference establishes expected output for
the evaluated workload.

It is not a certified standards-conformance
reference covering all possible H.264 streams.

See [Test Methodology](TEST_METHODOLOGY.md).

## 8. Fixed-resolution Validation

The functional validation includes five
principal fixed-resolution configurations.

| Resolution | Input FPS | Frames | NV12 reference bytes |
|---|---:|---:|---:|
| 640x384 | 30 | 60 | 22,118,400 |
| 1280x720 | 30 | 60 | 82,944,000 |
| 1280x720 | 60 | 120 | 165,888,000 |
| 1920x1080 | 30 | 60 | 186,624,000 |
| 1920x1080 | 60 | 120 | 373,248,000 |

All five configurations successfully complete
the corresponding exact-output regression tests.

The accepted output format is NV12.

The reference byte counts assume the expected
packed output layout.

The largest validated resolution is Full HD.

The highest evaluated input frame-rate
configuration is 60 FPS.

These values describe the validated test scope,
not the maximum physical capabilities of the
hardware video decoder.

## 9. H.264 Profile Validation

The validation campaign includes representative
Baseline, Main and High Profile workloads.

| Profile configuration | Resolution | Input FPS | Frames |
|---|---|---:|---:|
| Baseline | 640x384 | 30 | 60 |
| Main with I/P frames | 1280x720 | 30 | 60 |
| Main with B-frames | 1280x720 | 30 | 60 |
| High with B-frames | 1280x720 | 30 | 60 |
| High with B-frames | 1920x1080 | 30 | 60 |

The evaluated Main and High Profile streams
exercise inter-frame dependencies and, where
applicable, frame reordering.

The acceptance criteria require the complete
decoded output to match the software reference
in the expected output order.

The successful profile-specific tests establish
compatibility with the evaluated stream structures.

The project does not claim exhaustive support
for every H.264 profile, level, bitrate or
reference-frame configuration.

High 10 and other untested profile configurations
remain outside the validated scope.

## 10. Full Regression Matrix

The full regression acceptance consists of nine
fixed-resolution tests and three repetitions of
the dynamic-resolution workload.

| Test | Configuration | Frames | Transitions | Result |
|---|---|---:|---:|---|
| R01 | 640x384 Baseline | 60 | 0 | PASS |
| R02 | 720p30 Baseline | 60 | 0 | PASS |
| R03 | 720p60 Baseline | 120 | 0 | PASS |
| R04 | 1080p30 Baseline | 60 | 0 | PASS |
| R05 | 1080p60 Baseline | 120 | 0 | PASS |
| R06 | 720p Main I/P | 60 | 0 | PASS |
| R07 | 720p High with B-frames | 60 | 0 | PASS |
| R08 | 720p Main with B-frames | 60 | 0 | PASS |
| R09 | 1080p High with B-frames | 60 | 0 | PASS |
| R10 | Dynamic HD/FHD/HD | 180 | 2 | PASS |
| R11 | Dynamic HD/FHD/HD | 180 | 2 | PASS |
| R12 | Dynamic HD/FHD/HD | 180 | 2 | PASS |
| Total | 12 test executions | 1,200 | 6 | PASS |

The fixed-resolution subset contains 660 frames.

The dynamic-resolution subset contains 540 frames.

All 1,200 decoded frames match their corresponding
software reference output byte-for-byte.

The six dynamic transitions complete successfully.

The regression acceptance also verifies resource
restoration and relevant kernel error conditions.

The repeated dynamic tests assess repeatability
of the validated transition sequence.

They do not represent different transition types.

The identifiers used in this table describe the
public regression scenarios.

## 11. Dynamic Resolution Validation

The validated dynamic workload contains three
successive H.264 video segments.

```text
1280x720 -> 1920x1080 -> 1280x720
```

The workload contains 180 frames and two
resolution transitions.

| Segment | Resolution | Frames | Expected bytes |
|---|---|---:|---:|
| First | 1280x720 | 60 | 82,944,000 |
| Second | 1920x1080 | 60 | 186,624,000 |
| Third | 1280x720 | 60 | 82,944,000 |
| Total | Three segments | 180 | 352,512,000 |

```mermaid
flowchart LR
    A["HD: 60 frames"]
    B["FHD: 60 frames"]
    C["HD: 60 frames"]

    A -->|"Controlled session transition"| B
    B -->|"Controlled session transition"| C
```

The accepted decoding output preserves the
correct frame sequence and byte content across
both resolution changes.

The output comparison detects missing data,
incorrect output and unexpected trailing bytes.

The validation also examines the corresponding
format negotiation and hardware session events.

The test establishes correct processing of
the evaluated dynamic stream configuration.

It does not establish arbitrary dynamic
profile, bit-depth or codec switching.

## 12. Buffer and Frame Integrity

The hardware decoder can return CAPTURE buffers
that do not contain valid decoded video frames.

The compatibility implementation distinguishes
the relevant empty buffer returns from valid
frame output.

Empty buffers meeting the expected conditions
are recycled rather than delivered as frames.

The validation examines whether the resulting
decoded byte sequence contains exactly the
expected output.

Acceptance requires:

- No additional empty decoded frames.
- No missing expected output frames.
- No unexpected trailing output.
- Correct decoded frame order.
- Correct NV12 byte content.

The compatibility implementation includes a
bounded guard against excessive consecutive
empty CAPTURE returns.

The accepted workloads do not trigger this
failure condition.

The guard prevents indefinite processing of
unexpected empty buffer behavior.

This mechanism is not a general guarantee
against every possible malformed input stream
or hardware buffer failure.

## 13. Drain Completion

Dynamic format transitions require the active
hardware decoding session to complete its
pending work.

The compatibility implementation recognizes
the expected successful drain conditions:

- GST_FLOW_OK.
- GST_V4L2_FLOW_LAST_BUFFER.

Unexpected completion results prevent
successful transition acceptance.

The validation examines the expected drain
events and decoded reference output.

The accepted dynamic workload must preserve
all required frames across the transition.

A transition is not considered successful
merely because the next resolution can be
negotiated.

Correct output from the preceding segment
must also be preserved.

The implementation maintains appropriate
decoder input state until successful
session transition completion.

See [Architecture](ARCHITECTURE.md).

## 14. Hardware Session Lifecycle

The hardware session transition procedure
requires controlled device teardown and
reopening.

The accepted process-local descriptor
sequence is:

```text
Active session:        2 matching descriptors
After device closure:  0 matching descriptors
Next session:          controlled reopening
```

The device descriptor checks identify matching
references to the corresponding character
device within the decoding process.

The checks evaluate process-local state.

They do not establish that no other process
can access the hardware device.

The validation confirms the expected
session closure and reopening sequence
for the tested transitions.

The cumulative validation campaign contains
166 successful dynamic session transitions.

The accepted transition sequence is the
documented HD/FHD/HD configuration and
its repeated stability workload.

The hardware session state must remain
consistent with the decoder task, buffer pools
and format configuration.

Unexpected lifecycle conditions are not
treated as successful transitions.

## 15. Continuous Stability Acceptance

The principal stability evaluation consists
of two sequential workloads.

| Workload | Duration | Frames | Transitions |
|---|---:|---:|---:|
| Fixed-resolution workload | 180.014 s | 5,400 | 0 |
| Dynamic-resolution workload | 420.016 s | 12,600 | 140 |
| Total | 600.030 s | 18,000 | 140 |

All principal workload frames are compared
against their expected reference output.

The combined decoded data volume is:

    32,140,800,000 bytes

The output is verified through a streaming
comparison procedure.

The complete decoded data volume does not
need to be retained as raw output files.

Separate preflight workloads verify the
fixed and dynamic test configurations
before the principal stability workloads.

Including these preflight executions,
the stability acceptance covers:

- 18,480 byte-exact frames.
- 144 successful dynamic session transitions.
- 610.011 seconds of measured workload execution.

The principal stability duration remains
approximately 10 minutes.

The cumulative preflight-inclusive duration
must not be presented as one uninterrupted
decoding session.

Detailed observations are documented in
[Stability](STABILITY.md).

## 16. Hardware Resource Recovery

The validation campaign evaluates hardware
resource behavior before and after the
accepted decoding workloads.

The principal observed resource categories
include:

- Contiguous Memory Allocator state.
- Named CMA area allocation bitmap.
- Used allocation units.
- Maximum contiguous free units.
- DMA-BUF inventory.
- Process file descriptors.
- Process resident memory.
- Device availability following execution.

The reference CMA configuration provides
384 MiB of configured memory.

The validation checks the recorded allocation
state rather than relying exclusively on
the CmaFree value.

CmaFree can fluctuate due to normal Linux
memory activity and file caching.

The accepted workloads demonstrate restoration
of the recorded CMA allocation state.

The observed DMA-BUF inventory also returns
to the recorded baseline.

These results provide evidence of resource
recovery within the accepted test conditions.

They do not prove that the underlying driver
is free of all possible memory or resource
management defects.

## 17. Runtime Isolation Acceptance

The runtime uses a separately installed
GStreamer compatibility plugin.

Its selection is controlled by the process
environment and private registry.

The validation includes:

| Test | Result |
|---|---|
| Compatibility plugin selected in configured runtime | PASS |
| Original plugin retained in standard runtime | PASS |
| Cold private registry initialization | PASS |
| Warm private registry reuse | PASS |
| Relocated runtime package | PASS |
| User-owned installation prefix | PASS |
| Runtime without build SDK | PASS |
| Normal application exit-status propagation | PASS |

Other required GStreamer elements remain
available from the existing system runtime.

The compatibility implementation does not
require replacing the original system-wide
Video4Linux2 plugin.

The private registry and plugin path are
runtime configuration mechanisms.

They are not an operating-system sandbox.

The kernel driver and hardware decoder
remain shared resources.

## 18. Installer Acceptance

The installation manager is implemented using
the Python standard library.

The accepted deployment model installs
the package into a suitable user-owned prefix.

The installation acceptance verifies:

- Required package inventory.
- Packaged file checksums.
- Native plugin identity.
- Installation destination ownership.
- Installation destination permissions.
- Expected package directory structure.
- Correct executable command entry.
- Installed runtime functionality.
- Clean package removal.

The installer does not require execution
with root privileges.

The accepted installation behavior does not
replace system multimedia libraries.

The uninstaller removes the verified package
and its command entry while preserving
unrelated files.

The user registry cache is retained as
documented.

The validation includes installation into
a dedicated protected user prefix.

The suitability of the default installation
prefix remains conditional on its existing
ownership and permissions.

See [Installation](INSTALLATION.md).

## 19. Negative Installation Testing

The validation campaign also evaluates
controlled refusal behavior.

| Invalid or conflicting condition | Result |
|---|---|
| Duplicate installation | Refused |
| Modified package content | Refused |
| Modified license file | Refused |
| Conflicting command entry | Refused |
| Foreign command entry during removal | Refused |
| Unsafe destination permissions | Refused |
| Invalid command arguments | Refused |

These checks demonstrate the expected
behavior under the evaluated negative
test conditions.

The installation manager does not silently
overwrite an existing installation or
unrelated executable entry.

The refusal mechanisms are intended to
protect package integrity and reduce
accidental filesystem conflicts.

They do not establish comprehensive
protection against adversarial local
filesystem races or every possible
malicious package modification.

SHA-256 integrity verification is not
a digital publisher signature.

## 20. Post-reboot Acceptance

The validation includes persistent
installation operation after a system
maintenance update and reboot.

The updated environment includes the
following maintenance revisions:

| Component | Tested update |
|---|---|
| GNU libc | 2.39-0ubuntu8.12 to 2.39-0ubuntu8.13 |
| GStreamer Base maintenance packages | 1.24.2-1ubuntu0.7 to 1.24.2-1ubuntu0.8 |

The system update is separate from the
GROTAXE MVX installation process.

The native compatibility plugin retains
its expected SHA-256 identity.

The post-reboot hardware acceptance
includes:

| Scenario | Frames | Result |
|---|---:|---|
| Fixed-resolution Baseline | 60 | PASS |
| Full HD High with B-frames | 60 | PASS |
| Dynamic HD/FHD/HD | 180 | PASS |
| Total | 300 | PASS |

All 300 frames match the software
reference output byte-for-byte.

The two required dynamic transitions
also complete successfully.

The post-reboot acceptance verifies
runtime persistence, plugin selection,
registry operation and hardware
resource recovery.

The result establishes compatibility with
the specific updated environment.

It does not guarantee compatibility
with future maintenance updates or
alternative kernels.

## 21. Final Distribution Acceptance

The final binary distribution is
verified through archive extraction,
package installation and hardware
functional testing.

The accepted native plugin is
identified by its reference SHA-256
digest.

The final distribution hardware
acceptance matrix is:

| Scenario | Frames | Bytes | Transitions | Result |
|---|---:|---:|---:|---|
| Baseline | 60 | 22,118,400 | 0 | PASS |
| Full HD High with B-frames | 60 | 186,624,000 | 0 | PASS |
| Dynamic HD/FHD/HD | 180 | 352,512,000 | 2 | PASS |
| Total | 300 | 561,254,400 | 2 | PASS |

The decoded output matches the
software reference in all three
scenarios.

The distribution acceptance also
confirms:

- Binary archive integrity.
- Source archive integrity.
- Archive extraction integrity.
- Matching runtime script source.
- Package installation.
- Duplicate installation protection.
- Modified package refusal.
- Cold and warm registry operation.
- Correct decoder selection.
- Hardware resource recovery.
- Clean uninstallation.
- Preservation of unrelated files.

The public final-package dataset
is available at:

[tests/validation.tsv](../tests/validation.tsv)

The dataset represents the final
distribution acceptance only.

It does not contain every functional
test executed during the validation
campaign.

## 22. Reproducible Build Acceptance

The native compatibility plugin is
reconstructed from its corresponding
source distribution.

The source distribution includes:

- Exact Ubuntu GStreamer source base.
- Ordered functional compatibility patches.
- Dated modification notices.
- Native build system.
- Toolchain manifest.
- Reference native plugin checksum.
- Original runtime script source code.

The native build acceptance checks
the reconstructed ELF artifact
against the distributed reference.

The accepted reproduction produces
identical native plugin bytes.

The comparison is established through
SHA-256 identity and direct binary
comparison.

Repeated native compilation confirms
this result in the validated
build environment.

The result does not establish bit-exact
reproducibility on arbitrary independent
systems or identical archive metadata.

See [Build](BUILD.md).

## 23. Cumulative Validation Accounting

The complete functional validation
campaign records the following totals.

| Metric | Accepted total |
|---|---:|
| Frame-exact sessions | 37 |
| Bit-exact decoded frames | 21,900 |
| Successful dynamic session transitions | 166 |

The stability acceptance, including
its short preflight workloads,
contributes:

| Metric | Stability contribution |
|---|---:|
| Sessions | 4 |
| Frames | 18,480 |
| Dynamic transitions | 144 |

Other successful functional,
regression and deployment acceptance
sessions contribute:

| Metric | Other acceptance contribution |
|---|---:|
| Sessions | 33 |
| Frames | 3,420 |
| Dynamic transitions | 22 |

The combined totals are:

    18,480 + 3,420 = 21,900 frames

    144 + 22 = 166 dynamic transitions

    4 + 33 = 37 frame-exact sessions

The final package acceptance and
post-reboot acceptance are already
included in these cumulative totals.

The full regression acceptance is
also included.

They must not be added again when
reporting the complete validation
campaign.

The totals represent executed test
workloads, including repeated use
of the same source media.

## 24. Performance Validation Boundaries

The comparative benchmark campaign
contains five scenarios and three
repetitions per decoder per scenario.

| Metric | Performance campaign |
|---|---:|
| Software decoder runs | 15 |
| Hardware decoder runs | 15 |
| Total measured runs | 30 |
| Software counted frames | 1,260 |
| Hardware counted frames | 1,260 |
| Combined counted frames | 2,520 |

The timed benchmark executions
verify the expected frame count.

They do not perform a full byte-exact
comparison of every decoded frame
during every measured execution.

The 2,520 benchmark frames are not
included in the reported 21,900
bit-exact functional frame total.

The reported performance highlights
are:

- Maximum decoding speedup: 4.05x.
- Maximum CPU time reduction: 90.18%.
- Mean CPU time reduction: 79.05%.
- Highest median throughput: 143.39 FPS.

These values are specific to the
documented benchmark environment
and workloads.

See [Benchmarks](BENCHMARKS.md).

## 25. System Integrity Preservation

The accepted runtime and deployment
tests verify preservation of inspected
system components and configuration.

The validation checks include:

- Original GStreamer V4L2 plugin.
- Existing software decoder components.
- Existing device firmware.
- Relevant system multimedia binaries.
- System package inventory during
  controlled installation tests.
- Device access configuration.
- CPU frequency configuration.

The accepted installation procedures
do not modify these components.

A separately performed system
maintenance update is evaluated
as a distinct environment change.

It is not attributed to the
GROTAXE MVX installation process.

The integrity checks establish
preservation of the inspected
components.

They do not constitute a complete
forensic comparison of every system
file or running service.

## 26. Public Evidence

The public release provides:

| Evidence | Location |
|---|---|
| Final package validation dataset | tests/validation.tsv |
| Comparative performance dataset | tests/benchmarks.tsv |
| Test methodology | docs/TEST_METHODOLOGY.md |
| Continuous stability evaluation | docs/STABILITY.md |
| Native source build information | docs/BUILD.md |
| Native artifact checksum | source/manifests/expected-plugin.sha256 |
| Functional compatibility patches | source/patches/ |
| Runtime source code | runtime-source/ |

The public datasets contain selected
experimental summaries.

The complete original test harness,
encoded media corpus and individual
diagnostic logs are not included.

The documented procedures support
independent evaluation with equivalent
test configurations.

They do not guarantee exact repetition
of every original measured run.

The validation is project-generated
engineering evidence rather than
independent third-party certification.

## 27. Release Acceptance Conclusion

GROTAXE MVX v0.1.0 demonstrates
successful native RISC-V integration
with the validated Linlon MVX hardware
decoder through GStreamer.

The acceptance evidence establishes:

- Correct decoded NV12 output.
- Validated fixed-resolution H.264
  decoding through Full HD.
- Representative Baseline, Main and
  High Profile compatibility.
- Controlled dynamic resolution
  transitions.
- Observed hardware resource recovery.
- Bounded continuous stability.
- Process-local runtime operation.
- Verified installation and removal.
- Successful post-reboot operation.
- Bit-exact native binary reproduction.

The cumulative functional validation
contains 21,900 bit-exact decoded
frames and 166 successful dynamic
session transitions.

The final packaged distribution
passes its three-scenario hardware
acceptance.

These results establish the validated
release scope on the reference platform.

They do not establish universal hardware
support, exhaustive codec conformance or
production-scale reliability.

---

## Related Documentation

- [Architecture](ARCHITECTURE.md)
- [Hardware](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Benchmarks](BENCHMARKS.md)
- [Stability](STABILITY.md)
- [Achievements](ACHIEVEMENTS.md)
- [Installation](INSTALLATION.md)
- [Build](BUILD.md)
- [Limitations](LIMITATIONS.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
