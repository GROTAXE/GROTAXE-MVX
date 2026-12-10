# GROTAXE MVX — Test Methodology

**Functional Correctness, Performance Measurement and Engineering Acceptance**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Methodological principles](#1-methodological-principles)
- [Test architecture](#2-test-architecture)
- [Reference environment](#3-reference-environment)
- [Test workload design](#4-test-workload-design)
- [Synthetic media generation](#5-synthetic-media-generation)
- [Software reference generation](#6-software-reference-generation)
- [Hardware decoding verification](#7-hardware-decoding-verification)
- [Byte-exact comparison](#8-byte-exact-comparison)
- [Fixed-resolution regression testing](#9-fixed-resolution-regression-testing)
- [Dynamic resolution testing](#10-dynamic-resolution-testing)
- [Hardware session verification](#11-hardware-session-verification)
- [Continuous stability testing](#12-continuous-stability-testing)
- [Performance benchmark design](#13-performance-benchmark-design)
- [Frame counting and timing](#14-frame-counting-and-timing)
- [Performance calculations](#15-performance-calculations)
- [Memory and resource verification](#16-memory-and-resource-verification)
- [Thermal evaluation](#17-thermal-evaluation)
- [Kernel error inspection](#18-kernel-error-inspection)
- [Runtime and installation acceptance](#19-runtime-and-installation-acceptance)
- [Reproducible build verification](#20-reproducible-build-verification)
- [Acceptance criteria](#21-acceptance-criteria)
- [Evidence and reproducibility boundaries](#22-evidence-and-reproducibility-boundaries)
- [Methodological limitations](#23-methodological-limitations)
- [Independent evaluation](#24-independent-evaluation)

---

## 1. Methodological Principles

GROTAXE MVX uses an evidence-based engineering
validation methodology.

Hardware decoder registration is not treated as sufficient
evidence of functional correctness.

A successful decoding command is also insufficient when
the actual output frames have not been verified.

The validation methodology distinguishes between:

1. Native software compatibility.
2. Hardware decoder availability.
3. Correct decoded output.
4. Controlled hardware session behavior.
5. Resource recovery.
6. Decoding performance.
7. Continuous operational stability.
8. Distribution and installation integrity.
9. Reproducible source compilation.

Each validation area uses specific acceptance criteria.

The objective is to demonstrate functional correctness
and measurable performance improvements without
overstating the tested release scope.

## 2. Test Architecture

The validation campaign consists of complementary
test categories.

| Category | Primary objective |
|---|---|
| Environment validation | Verify architecture, dependencies and device access |
| Fixed-resolution decoding | Verify exact decoded video output |
| Profile testing | Evaluate representative H.264 stream configurations |
| Dynamic resolution testing | Verify output and hardware session transitions |
| Regression testing | Confirm consistent decoding across the test matrix |
| Stability testing | Evaluate sustained operation and resource behavior |
| Performance benchmarking | Measure throughput and CPU execution time |
| Runtime acceptance | Confirm isolated plugin selection |
| Installation acceptance | Verify installation and removal behavior |
| Post-reboot testing | Confirm persistent runtime availability |
| Build verification | Establish native binary reproducibility |

```mermaid
flowchart TD
    A["Platform and runtime verification"]
    B["Input stream preparation"]
    C["Software reference generation"]
    D["Hardware decoding"]
    E["Byte-exact comparison"]
    F["Resource and kernel checks"]
    G["Regression and stability tests"]
    H["Performance measurements"]
    I["Deployment acceptance"]

    A --> B --> C --> D --> E --> F
    F --> G
    G --> H
    G --> I
```

This diagram represents the relationship between the
validation categories.

Performance measurements and functional reference
comparisons use different procedures.

## 3. Reference Environment

| Component | Configuration |
|---|---|
| Board | Orange Pi RV2 |
| SoC | Ky X1 |
| CPU architecture | RISC-V64 |
| CPU cores | 8 |
| CPU frequency | 1.6 GHz |
| CPU governor | userspace |
| Memory | 8 GB |
| Configured CMA | 384 MiB |
| Operating system | Ubuntu 24.04.5 LTS |
| Kernel | 6.6.63-ky |
| GStreamer | 1.24.2 |
| Device driver | mvx |
| Hardware device | /dev/video0 |
| Hardware decoder | Linlon MVX |
| Codec | H.264 |
| Output format | NV12 |
| Memory mode | MMAP |

The reference environment supplies the existing kernel
driver, firmware and system multimedia libraries.

The compatibility implementation is selected through
a controlled GStreamer environment.

The original system plugin remains available independently.

The comparative performance tests use passive copper
cooling.

The continuous stability tests use copper heatsinks
and active fan cooling.

The test environment configuration is not automatically
applied by GROTAXE MVX.

## 4. Test Workload Design

The functional workloads are selected to exercise
representative decoder behavior.

The validation matrix includes:

- A compact Baseline stream.
- HD decoding at 30 and 60 FPS.
- Full HD decoding at 30 and 60 FPS.
- Main Profile with I/P frames.
- Main Profile with B-frames.
- High Profile with B-frames.
- Dynamic resolution transitions.

The workload design uses synthetic encoded streams.

Synthetic workloads provide controllable dimensions,
frame counts and stream structures without requiring
private recordings.

They are useful for deterministic output comparison.

However, they do not represent every real-world
multimedia workload.

The campaign is not a comprehensive H.264 standards
conformance suite.

## 5. Synthetic Media Generation

The following example describes a representative
60-frame fixed-resolution Baseline test.

The test requires FFmpeg with libx264 support.

The encoder is used only for test media generation.

It is not a hardware encoding feature supplied by
GROTAXE MVX.

Create a new working directory:

```bash
TESTDIR=$(mktemp -d)
cd "$TESTDIR"
```

Generate the encoded sample:

```bash
ffmpeg \
    -nostdin \
    -n \
    -f lavfi \
    -i testsrc2=size=640x384:rate=30 \
    -frames:v 60 \
    -c:v libx264 \
    -threads 2 \
    -profile:v baseline \
    -preset ultrafast \
    -tune zerolatency \
    -pix_fmt yuv420p \
    -g 30 \
    -bf 0 \
    -f h264 \
    sample.h264
```

The reference test parameters are:

| Property | Value |
|---|---|
| Resolution | 640x384 |
| Encoded frame rate | 30 FPS |
| Frame count | 60 |
| Profile | Baseline |
| B-frames | Disabled |
| Input representation | H.264 elementary stream |

Other workload configurations are generated using
the appropriate dimensions, frame rates and encoding
parameters.

Encoded test files may vary with encoder versions and
configuration.

A newly generated stream must be paired with its own
software reference output.

## 6. Software Reference Generation

The reference decoding path uses the GStreamer
software decoder `avdec_h264`.

The decoded output is converted to NV12.

Example:

```bash
gst-launch-1.0 -q \
    filesrc location=sample.h264 \
    ! h264parse \
    ! avdec_h264 \
    ! videoconvert \
    ! video/x-raw,format=NV12,width=640,height=384 \
    ! filesink location=reference.nv12 sync=false
```

The software reference is generated from the same
encoded stream supplied to the hardware decoder.

The reference represents the expected decoded byte
sequence for the evaluated workload.

It is not an independently certified H.264 conformance
reference.

The reference decoder, output format and frame layout
must remain consistent with the comparison procedure.

## 7. Hardware Decoding Verification

The validated hardware pipeline uses explicit
decoder selection.

```bash
grotaxe-mvx run -- \
    gst-launch-1.0 -q \
    filesrc location=sample.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12,width=640,height=384 \
    ! filesink location=hardware.nv12 sync=false
```

The command assumes that the installed CLI is
available in PATH.

The output dimensions are fixed for this specific
fixed-resolution workload.

The hardware and software output files are compared
after successful pipeline execution.

The installed CLI also provides direct reference
verification:

```bash
grotaxe-mvx self-test sample.h264 reference.nv12
```

The self-test streams decoded hardware output into
the comparison operation.

This avoids requiring a second complete raw output
file for the hardware comparison.

## 8. Byte-exact Comparison

Functional acceptance requires matching decoded bytes.

For stored output files:

```bash
sha256sum reference.nv12 hardware.nv12

cmp reference.nv12 hardware.nv12
```

The comparison must confirm identical content.

Equal frame counts alone do not establish equivalent
decoded output.

Equal file sizes alone are also insufficient.

### Expected output size

For tightly packed NV12 video:

    Frame bytes = width * height * 3 / 2

The expected 60-frame sample size is:

    640 * 384 * 3 / 2 * 60 = 22,118,400 bytes

The calculation assumes the expected packed output
layout without additional stride padding.

The selected reference workloads use matching output
layouts.

A mismatch in dimensions, stride, frame order or
pixel format must be investigated before a comparison
can be interpreted.

### Acceptance requirements

A fixed-resolution test requires:

- Successful decoding completion.
- Expected output length.
- Exact reference-byte equality.
- No unexpected trailing data.
- Acceptable resource recovery.
- No disqualifying kernel errors.

A matching output establishes correctness for the
specific evaluated input.

## 9. Fixed-resolution Regression Testing

The regression test matrix covers the following
fixed-resolution configurations.

| Workload | Frames | Expected packed NV12 bytes |
|---|---:|---:|
| 640x384 Baseline | 60 | 22,118,400 |
| 720p30 Baseline | 60 | 82,944,000 |
| 720p60 Baseline | 120 | 165,888,000 |
| 1080p30 Baseline | 60 | 186,624,000 |
| 1080p60 Baseline | 120 | 373,248,000 |
| 720p Main I/P | 60 | 82,944,000 |
| 720p High with B-frames | 60 | 82,944,000 |
| 720p Main with B-frames | 60 | 82,944,000 |
| 1080p High with B-frames | 60 | 186,624,000 |

The fixed-resolution matrix contains 660 decoded frames.

Three repetitions of the 180-frame dynamic workload
extend the full regression matrix to 12 scenarios
and 1,200 decoded frames.

All 1,200 frames in the full regression acceptance
match their reference output byte-for-byte.

The dynamic repetitions include six successful
resolution transitions.

The matrix evaluates representative workloads rather
than exhaustive profile-level combinations.

## 10. Dynamic Resolution Testing

Dynamic resolution validation evaluates the decoder's
ability to process a stream containing successive
video configurations.

The validated sequence is:

    1280x720 -> 1920x1080 -> 1280x720

The encoded test input is prepared as a dynamic
H.264 elementary stream containing three segments.

Each segment contains 60 frames.

The corresponding software reference contains the
decoded NV12 frames in the correct segment order.

| Segment | Resolution | Frames | Expected bytes |
|---|---|---:|---:|
| 1 | 1280x720 | 60 | 82,944,000 |
| 2 | 1920x1080 | 60 | 186,624,000 |
| 3 | 1280x720 | 60 | 82,944,000 |
| Total | Three segments | 180 | 352,512,000 |

The dynamic pipeline must permit output dimension
renegotiation.

Example:

```bash
grotaxe-mvx run -- \
    gst-launch-1.0 \
    filesrc location=dynamic.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12 \
    ! fakesink sync=false
```

The output caps intentionally do not force a fixed
width or height.

A dynamic test must verify output order across both
resolution changes.

The reference comparison detects missing, incorrect
or unexpectedly repeated output bytes.

A valid dynamic stream must be prepared with suitable
codec configuration boundaries.

Arbitrary concatenation of media files is not
established as a universally valid preparation method.

The original benchmark corpus is not distributed with
this release.

## 11. Hardware Session Verification

Dynamic decoding requires additional state validation.

The test procedure verifies:

- Initial CAPTURE configuration.
- Valid decoded frame output.
- Decoder drain acceptance.
- Pending frame completion.
- Buffer pool teardown.
- Device descriptor release.
- Controlled hardware session reopening.
- Negotiation of the next decoded format.

### Device descriptor criterion

The validated session transition checks matching
character-device references in the decoding process.

The expected lifecycle is:

```text
Before session closure: 2 matching descriptors
After session closure:  0 matching descriptors
Next session:          controlled reopening
```

The descriptor count is process-local.

It does not establish global hardware exclusivity.

Other processes can still share the kernel device.

### Drain criterion

The expected drain completion is either normal success
or the appropriate V4L2 last-buffer completion flow.

Unexpected drain results, incomplete frame accounting
or invalid device lifecycle conditions fail acceptance.

The validation campaign records 166 successful dynamic
session transitions across the accepted workloads.

These transitions include repetitions of the same
validated resolution sequence.

They are not 166 different transition configurations.

## 12. Continuous Stability Testing

The principal continuous stability evaluation lasts
approximately 600 seconds.

It consists of two controlled workloads.

| Workload | Duration | Decoded frames |
|---|---:|---:|
| Fixed-resolution decoding | 180.014 s | 5,400 |
| Dynamic-resolution decoding | 420.016 s | 12,600 |
| Total | 600.030 s | 18,000 |

The principal dynamic workload includes 140 hardware
session transitions.

Short preflight workloads are performed separately.

The stability workloads use paced decoding at
approximately 30 frames per second.

The decoded output is compared with the expected
reference sequence through a streaming comparison
procedure.

This allows sustained functional verification without
storing the complete raw decoded workload.

The monitored properties include:

- Output frame correctness.
- Process resident memory.
- Open file descriptors.
- Hardware session transitions.
- CMA allocation state.
- DMA-BUF inventory.
- Thermal sensor readings.
- Relevant kernel errors.

The principal 10-minute stability workload processes
32,140,800,000 decoded bytes.

The validation provides evidence of correct operation
within the evaluated duration and workloads.

It does not establish multi-hour or production-scale
reliability.

See [Stability](STABILITY.md) for the detailed results.

## 13. Performance Benchmark Design

The comparative benchmark campaign evaluates software
and hardware decoding using equivalent input streams.

Five workloads are evaluated.

Each workload is processed:

- Three times using software decoding.
- Three times using hardware decoding.

The campaign contains 30 measured runs.

The software decoder is `avdec_h264`, followed by
conversion to NV12.

The hardware decoder is `v4l2h264dec`, using the
GROTAXE MVX compatibility implementation and MMAP
memory modes.

Both paths use a non-rendering output sink.

The sink is not synchronized to playback time.

Raw decoded video is not written to disk.

This provides a comparison of complete decoding
pipeline throughput rather than storage write
performance or display synchronization.

The CPU frequency is held at 1.6 GHz for the
comparative benchmark environment.

The benchmark campaign uses passive copper heatsinks.

## 14. Frame Counting and Timing

A valid benchmark run must process the expected
number of decoded frames.

The reference benchmark uses GStreamer fakesink
buffer messages for output frame counting.

The relevant sink configuration includes:

```text
fakesink name=counter sync=false silent=false enable-last-sample=false
```

Verbose GStreamer output exposes the sink's
buffer-processing messages.

The expected buffer count is verified after execution.

In the evaluated pipelines, the counted decoded
buffers represent the expected output frames.

### Timing measurements

The recorded timing properties include:

- Wall-clock execution time.
- User-mode CPU execution time.
- Kernel-mode CPU execution time.

The measured elapsed time includes GStreamer process
startup and termination overhead.

The benchmark is not a direct measurement of
hardware decoder execution cycles.

### Independent timing example

The following example illustrates an equivalent
software decoding measurement structure:

```bash
/usr/bin/time -p \
    gst-launch-1.0 -v \
    filesrc location=sample.h264 \
    ! h264parse \
    ! avdec_h264 \
    ! videoconvert \
    ! video/x-raw,format=NV12 \
    ! fakesink name=counter sync=false silent=false enable-last-sample=false \
    > software.log 2> software.time
```

The comparable hardware path is:

```bash
grotaxe-mvx run -- \
    /usr/bin/time -p \
    gst-launch-1.0 -v \
    filesrc location=sample.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12 \
    ! fakesink name=counter sync=false silent=false enable-last-sample=false \
    > hardware.log 2> hardware.time
```

Use a new private working directory for these files.

An example buffer-message count is:

```bash
grep -cE 'last-message = .*chain[[:space:]]' software.log

grep -cE 'last-message = .*chain[[:space:]]' hardware.log
```

Inspect the logs to confirm that the counted messages
belong to the intended output sink.

The examples illustrate the measurement approach.

They are not distributed as an exact replay of all
original benchmark orchestration and logging procedures.

## 15. Performance Calculations

### Decoding throughput

```text
FPS = decoded frame count / elapsed wall-clock seconds
```

A run with an incorrect decoded frame count must
not be accepted as a valid throughput measurement.

### CPU execution time

```text
CPU time = user time + system time
```

This measures accumulated CPU execution time rather
than elapsed application duration.

### Relative speedup

```text
Speedup = hardware FPS / software FPS
```

### CPU time reduction

```text
CPU time reduction (%) =
    (1 - hardware CPU time / software CPU time) * 100
```

### Process CPU utilization

```text
CPU utilization (%) =
    CPU time / elapsed wall-clock time * 100
```

The process CPU utilization scale uses 100 percent
for one fully occupied logical CPU.

### Normalized eight-core capacity

```text
Normalized capacity share (%) =
    process CPU utilization (%) / 8
```

This calculation does not measure unrelated processes
or the total CPU load of the operating system.

### Scenario-level summary

The reported benchmark summary uses scenario-level
median measurements from three runs per decoder.

The median reduces the influence of a single
unusually fast or slow execution.

With three repetitions, the median is the middle
ordered observation for the selected metric.

The reported mean CPU time reduction is the arithmetic
mean of the five scenario-level percentage reductions.

It is 79.05%.

The reported maximum speedup is approximately 4.05x.

The reported maximum CPU time reduction is 90.18%.

Independent rounding and metric aggregation may create
small differences when ratios are recalculated from
displayed values.

## 16. Memory and Resource Verification

Hardware video decoding requires memory and buffer
resources supplied through the kernel driver.

The validation methodology distinguishes available
memory from allocated hardware resource state.

### General memory observation

```bash
grep -E '^(MemAvailable|Cached|CmaTotal|CmaFree):' \
    /proc/meminfo
```

The CmaFree value can fluctuate due to general system
memory activity and file caching.

A change in CmaFree alone does not establish a driver
memory leak.

### CMA area inspection

Advanced resource verification examines the named
CMA area through the kernel debug interface.

The inspected properties include:

- Allocation count.
- Bitmap order.
- Used allocation units.
- Maximum contiguous free units.
- Allocation bitmap checksum.

Access to these diagnostics requires an appropriate
kernel configuration and operator permissions.

The CMA bitmap is compared before and after the
accepted workload.

### DMA-BUF inventory

The validation also examines the available kernel
DMA-BUF resource inventory.

A successful resource recovery check requires the
observed inventory to return to the expected baseline.

### File cache handling

When large validation files affect available memory,
file-specific cache advice can be used to reduce
the influence of those test files.

The controlled validation procedure uses scoped
POSIX_FADV_DONTNEED advice for the relevant files.

This is advisory and does not guarantee immediate
cache eviction.

It is distinct from globally dropping kernel caches.

The project does not require modification of global
kernel memory settings.

## 17. Thermal Evaluation

Thermal monitoring is used to establish the observed
test environment conditions.

The comparative benchmark uses passive copper cooling.

The continuous stability workload uses active cooling
in addition to copper heatsinks.

The reported temperatures correspond to available
CPU-cluster thermal sensors.

They are not necessarily measurements of the VPU
junction temperature.

The CLI self-test uses a conservative thermal guard
of 85 degrees Celsius.

It also requires the applicable readable sensor
conditions to be satisfied.

The threshold is a software test safeguard.

It is not a certified maximum operating temperature.

The thermal observations do not constitute a controlled
energy-efficiency or cooling-system comparison.

## 18. Kernel Error Inspection

Hardware compatibility evaluation includes inspection
of relevant kernel messages.

The test interval is bounded so that unrelated earlier
kernel messages are not automatically attributed to
the current workload.

Disqualifying failure categories include:

- Hardware MMU aborts.
- Relevant firmware processing errors.
- Hardware streaming initialization failures.
- Unexpected stream teardown failures.
- Relevant memory allocation failures.
- Kernel call traces and fatal faults.
- Out-of-memory conditions.

The observed messages must be interpreted in the
context of the corresponding test execution.

A successful scan for known error patterns does not
prove the absence of every possible driver defect.

## 19. Runtime and Installation Acceptance

Distribution acceptance verifies the packaged product
in an isolated user-owned installation prefix.

The tested areas include:

- Archive SHA-256 integrity.
- Exact extracted file inventory.
- Native plugin integrity.
- Package installation.
- Duplicate installation refusal.
- Modified package refusal.
- Cold registry initialization.
- Warm registry operation.
- Correct plugin selection.
- Application exit-status preservation.
- Hardware decoding self-test.
- Clean uninstallation.
- Preservation of unrelated user files.
- Preservation of the original system plugin.

The final packaged distribution acceptance includes
three hardware decoding scenarios.

| Test | Frames | Expected bytes | Transitions |
|---|---:|---:|---:|
| Baseline | 60 | 22,118,400 | 0 |
| Full HD High with B-frames | 60 | 186,624,000 | 0 |
| Dynamic resolution | 180 | 352,512,000 | 2 |
| Total | 300 | 561,254,400 | 2 |

All 300 frames match the software reference
byte-for-byte.

This final package acceptance is included in the
cumulative functional validation totals.

It is not an additional 300 frames to be added
again to the reported campaign total.

The validation also includes operation after a system
maintenance update and reboot.

The tested update compatibility applies to the
specific software environment examined.

## 20. Reproducible Build Verification

The native plugin is reconstructed from the exact
Ubuntu GStreamer source base and ordered patches.

The source build verification includes:

- Source distribution integrity.
- Ordered patch application.
- Native RISC-V compilation.
- ELF architecture inspection.
- Dynamic library dependency inspection.
- Absence of embedded RPATH and RUNPATH.
- SHA-256 comparison.
- Direct binary comparison.

The reference native plugin SHA-256 digest is:

```text
417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40
```

Repeated compilation in the validated native build
environment produces an identical plugin artifact.

This establishes bit-exact native binary
reproducibility within that environment.

It does not establish reproduction on arbitrary
independent systems or byte-identical archive metadata.

See [Build](BUILD.md).

## 21. Acceptance Criteria

The principal acceptance criteria are summarized below.

| Validation area | Acceptance criterion |
|---|---|
| Environment | Required platform and runtime available |
| Native plugin | Expected SHA-256 digest |
| Decoder selection | Expected installed compatibility plugin |
| Functional decoding | Successful completion and correct output |
| Output integrity | Byte-for-byte reference equality |
| Fixed resolution | Expected dimensions and frame sequence |
| Dynamic resolution | Correct output across the tested transitions |
| Drain behavior | Expected completion flow and frame accounting |
| Session lifecycle | Expected descriptor release and reopening |
| Resource recovery | Recorded CMA and DMA-BUF state restored |
| Benchmarking | Expected frame count and successful execution |
| Stability | Correct output throughout the bounded workload |
| Kernel inspection | No disqualifying errors in the evaluated interval |
| Installation | Verified package installed successfully |
| Negative installation tests | Invalid or conflicting packages refused |
| Removal | Verified installation removed without unrelated file loss |
| Build | Reference native artifact reproduced byte-for-byte |

A failed mandatory criterion prevents acceptance
of the corresponding test.

A test may be withheld when its prerequisites are
not satisfied.

A withheld test must not be counted as a successful
functional execution.

## 22. Evidence and Reproducibility Boundaries

The cumulative functional validation campaign
contains:

- 21,900 byte-exact validated frames.
- 166 successful dynamic session transitions.
- A principal continuous stability workload of 600.030 seconds.

The performance campaign separately contains:

- Five comparative scenarios.
- Three repetitions per decoder and scenario.
- 30 measured executions.
- 2,520 counted decoded frames.

These two frame-counting categories are distinct.

The performance benchmark frame counts are not
represented as additional byte-exact output validation.

The cumulative functional totals include repeated
tests and deployment acceptance.

The totals do not represent unique input media frames.

The final package acceptance is documented separately
to distinguish distribution-specific verification
from the cumulative implementation validation.

### Public evidence

The repository includes:

- Scenario-level performance data.
- Final distribution validation data.
- Benchmark methodology.
- Functional validation summaries.
- Native binary integrity information.
- Corresponding source code.

The release does not distribute the complete internal
test harness, original benchmark corpus or every
individual execution log.

The documentation therefore supports methodological
reproduction and independent evaluation, but not an
exact reconstruction of every original measured run.

## 23. Methodological Limitations

The validation methodology does not establish:

- Exhaustive H.264 standards conformance.
- Universal multimedia application compatibility.
- Maximum physical hardware throughput.
- All profile and level combinations.
- Validated 4K decoding.
- General zero-copy operation.
- Concurrent hardware decoder stability.
- Multi-hour reliability.
- Statistical confidence intervals for all workloads.
- Energy consumption measurements.
- Certified device thermal limits.
- Complete security or vulnerability coverage.

The results apply to the validated reference
environment and tested workloads.

The release scope is described in
[Limitations](LIMITATIONS.md).

## 24. Independent Evaluation

An independent evaluator can use the following sequence.

1. Identify the target hardware and software environment.
2. Verify the release archive and native artifact.
3. Install GROTAXE MVX into a suitable user-owned prefix.
4. Verify runtime compatibility and decoder selection.
5. Generate a short synthetic H.264 workload.
6. Produce the matching software NV12 reference.
7. Verify hardware output byte-for-byte.
8. Repeat with representative stream configurations.
9. Evaluate resource recovery.
10. Measure equivalent software and hardware pipelines.
11. Record all execution conditions and frame counts.
12. Compare scenario-level results without mixing different
    resolutions, codecs or output formats.

Independent results should identify the exact platform,
software versions, stream configuration, decoder
selection, measurement procedure and observed outcome.

Differences from the reference measurements should be
reported rather than silently normalized away.

---

## Related Documentation

- [Hardware](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Usage](USAGE.md)
- [Benchmarks](BENCHMARKS.md)
- [Validation](VALIDATION.md)
- [Stability](STABILITY.md)
- [Achievements](ACHIEVEMENTS.md)
- [Limitations](LIMITATIONS.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
