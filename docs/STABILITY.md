# GROTAXE MVX — Stability and Resource Evaluation

**Continuous Hardware Decoding, Memory Behavior and Session Reliability**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Evaluation objectives](#1-evaluation-objectives)
- [Executive summary](#2-executive-summary)
- [Reference environment](#3-reference-environment)
- [Stability workload architecture](#4-stability-workload-architecture)
- [Preflight acceptance](#5-preflight-acceptance)
- [Fixed-resolution workload](#6-fixed-resolution-workload)
- [Dynamic-resolution workload](#7-dynamic-resolution-workload)
- [Combined stability results](#8-combined-stability-results)
- [Decoded data volume](#9-decoded-data-volume)
- [Streaming output verification](#10-streaming-output-verification)
- [Resident memory behavior](#11-resident-memory-behavior)
- [File descriptor behavior](#12-file-descriptor-behavior)
- [CMA allocation recovery](#13-cma-allocation-recovery)
- [DMA-BUF resource recovery](#14-dma-buf-resource-recovery)
- [Hardware session recovery](#15-hardware-session-recovery)
- [Thermal observations](#16-thermal-observations)
- [Kernel and decoder error inspection](#17-kernel-and-decoder-error-inspection)
- [Stability acceptance criteria](#18-stability-acceptance-criteria)
- [Relationship to overall validation](#19-relationship-to-overall-validation)
- [Interpretation and limitations](#20-interpretation-and-limitations)
- [Recommended extended evaluation](#21-recommended-extended-evaluation)
- [Conclusion](#22-conclusion)

---

## 1. Evaluation Objectives

GROTAXE MVX uses a controlled stability
evaluation to examine hardware decoder
behavior during sustained workloads.

A successful short decoding command
does not independently establish reliable
repeated hardware operation.

The stability evaluation therefore
examines functional output and hardware
resource behavior over a longer
controlled execution period.

Its principal objectives are:

- Verify sustained decoded output correctness.
- Evaluate fixed-resolution decoding.
- Evaluate repeated dynamic resolution changes.
- Observe process resident memory behavior.
- Observe open file descriptor behavior.
- Verify controlled hardware session transitions.
- Evaluate contiguous memory allocation recovery.
- Evaluate DMA-BUF resource recovery.
- Observe hardware thermal conditions.
- Inspect relevant kernel and decoder errors.

The evaluation is designed as a bounded
engineering acceptance exercise.

It is not a production-scale endurance
certification or a complete driver
stress-testing suite.

## 2. Executive Summary

| Stability indicator | Observed result |
|---|---:|
| Principal workload duration | 600.030 s |
| Principal decoded frames | 18,000 |
| Principal decoded data volume | 32,140,800,000 bytes |
| Principal dynamic transitions | 140 |
| Fixed workload RSS change | 0 KiB |
| Dynamic workload RSS change | +12 KiB |
| Observed process FD count | 25 |
| Minimum observed CmaFree | 370,088 kB |
| Final observed CmaFree | 370,432 kB |
| Peak CPU-cluster temperature | 45 degrees Celsius |
| CMA allocation state recovery | PASS |
| DMA-BUF inventory recovery | PASS |
| Relevant kernel error acceptance | PASS |
| Exact decoded output | PASS |

The principal stability workloads are
executed sequentially.

They comprise approximately three minutes
of fixed-resolution decoding and seven
minutes of dynamic-resolution decoding.

The output comparison validates every
expected decoded frame within the
evaluated workloads.

Separate short preflight tests are
performed before the principal
stability workloads.

## 3. Reference Environment

| Component | Stability configuration |
|---|---|
| Board | Orange Pi RV2 |
| Processor | Ky X1 |
| Architecture | Native Linux riscv64 |
| CPU cores | 8 |
| CPU frequency | 1.6 GHz |
| System memory | 8 GB |
| Configured CMA | 384 MiB |
| Hardware video decoder | Linlon MVX |
| Driver | mvx |
| Device | /dev/video0 |
| Operating system | Ubuntu 24.04.5 LTS |
| Kernel | 6.6.63-ky |
| GStreamer | 1.24.2 |
| Codec | H.264 |
| Output | NV12 |
| Queue memory mode | MMAP |
| Principal workload pacing | Approximately 30 FPS |
| Cooling | Copper heatsinks and active fan |

The CPU frequency configuration is a
property of the reference test environment.

GROTAXE MVX does not automatically
configure CPU frequency or thermal policies.

The stability cooling configuration differs
from the passive copper cooling used
during the comparative performance
benchmarks.

See [Hardware](HARDWARE.md).

## 4. Stability Workload Architecture

The stability evaluation uses two
complementary workload types.

The fixed-resolution workload examines
continued decoding under one negotiated
video configuration.

The dynamic-resolution workload introduces
repeated HD and Full HD format changes.

```mermaid
flowchart TD
    A["Runtime and resource precheck"]
    P0["Fixed-resolution preflight"]
    P1["Dynamic-resolution preflight"]
    B["Fixed resolution: 180 seconds"]
    C["Resource recovery check"]
    D["Dynamic resolution: 420 seconds"]
    E["Final resource recovery"]
    F["Kernel and output acceptance"]

    A --> P0 --> P1 --> B --> C --> D --> E --> F
```

Each workload has an expected decoded
output sequence.

The output is compared with the
corresponding software reference.

The workloads are paced to approximately
30 decoded frames per second.

The stability pacing is distinct from
the unrestricted throughput measurements
used for performance benchmarking.

## 5. Preflight Acceptance

Short preliminary workloads verify the
test configuration and expected
hardware decoding behavior.

| Preflight workload | Frames | Duration | Transitions |
|---|---:|---:|---:|
| Fixed resolution | 120 | 2.133 s | 0 |
| Dynamic resolution | 360 | 7.848 s | 4 |
| Total | 480 | 9.981 s | 4 |

The corresponding decoded data volume is:

| Workload | Verified bytes |
|---|---:|
| Fixed-resolution preflight | 165,888,000 |
| Dynamic-resolution preflight | 705,024,000 |
| Total | 870,912,000 |

All preflight frames match the expected
reference byte sequence.

The expected dynamic session transitions
complete successfully.

The preflight measurements are separate
from the principal 600.030-second
stability duration.

They are included in the complete
stability acceptance contribution
to the cumulative functional validation.

## 6. Fixed-resolution Workload

The first principal workload evaluates
continued H.264 hardware decoding
at a constant video resolution.

| Property | Result |
|---|---:|
| Resolution | 1280x720 |
| Nominal frame rate | 30 FPS |
| Duration | 180.014 s |
| Decoded frames | 5,400 |
| Dynamic transitions | 0 |
| Decoded bytes | 7,464,960,000 |
| Exact output comparison | PASS |
| Pipeline completion | PASS |

The workload maintains one negotiated
video resolution throughout its execution.

All expected output frames match the
software-derived reference sequence.

The fixed-resolution workload provides
a baseline for evaluating resident
memory and resource behavior without
dynamic hardware session reopening.

The test does not require storage
of the complete decoded raw video output.

## 7. Dynamic-resolution Workload

The second principal workload evaluates
repeated format changes between HD
and Full HD video.

The validated repeating sequence is:

    1280x720 -> 1920x1080 -> 1280x720

A reference sequence contains 180 frames
and two hardware session transitions.

The principal dynamic workload repeats
this sequence 70 times.

| Property | Result |
|---|---:|
| Duration | 420.016 s |
| Nominal frame rate | 30 FPS |
| Repeated reference sequences | 70 |
| Decoded frames | 12,600 |
| Successful dynamic transitions | 140 |
| Decoded bytes | 24,675,840,000 |
| Exact output comparison | PASS |
| Hardware session lifecycle | PASS |
| Pipeline completion | PASS |

The dynamic workload exercises repeated:

- Decoder draining.
- Buffer pool lifecycle management.
- Device closure.
- Descriptor release verification.
- Hardware session reopening.
- Format initialization.
- CAPTURE queue reconfiguration.
- Continued decoded frame delivery.

The reference comparison confirms that
the complete decoded byte sequence
matches the expected result.

The accepted workload contains 140
successful session transitions.

These are repetitions of the validated
format changes, not 140 distinct
resolution configurations.

## 8. Combined Stability Results

The two principal workloads produce
the following combined results.

| Metric | Fixed workload | Dynamic workload | Total |
|---|---:|---:|---:|
| Duration (s) | 180.014 | 420.016 | 600.030 |
| Frames | 5,400 | 12,600 | 18,000 |
| Dynamic transitions | 0 | 140 | 140 |
| Output integrity | PASS | PASS | PASS |

The principal stability workload
duration is approximately 10 minutes.

The combined principal workload
frame count is 18,000.

The two workloads are independent
decoding sessions executed sequentially.

The combined duration must not be
interpreted as a single uninterrupted
process execution.

### Workload distribution

```mermaid
pie showData
    title Principal stability frames
    "Fixed resolution" : 5400
    "Dynamic resolution" : 12600
```

The dynamic-resolution workload
accounts for 70 percent of the
principal decoded frame count.

It exercises the hardware session
transition mechanisms repeatedly.

## 9. Decoded Data Volume

The stability evaluation processes
a substantial decoded data volume.

| Workload | Verified NV12 bytes |
|---|---:|
| Fixed resolution | 7,464,960,000 |
| Dynamic resolution | 24,675,840,000 |
| Principal total | 32,140,800,000 |

The principal combined data volume
is approximately 32.14 GB using
decimal storage units.

It is approximately 29.93 GiB using
binary storage units.

These figures describe decoded video
bytes processed and compared.

They are not measurements of
allocated system memory, storage
occupancy or network throughput.

### Fixed-resolution calculation

For the expected packed 720p NV12
reference layout:

    Frame bytes = 1280 * 720 * 3 / 2

    Frame bytes = 1,382,400

    1,382,400 * 5,400 = 7,464,960,000 bytes

### Dynamic-resolution calculation

The 180-frame reference sequence
contains 352,512,000 decoded bytes.

The principal dynamic workload
repeats that sequence 70 times.

    352,512,000 * 70 = 24,675,840,000 bytes

### Preflight-inclusive total

Including the two short preflight
workloads:

    32,140,800,000 + 870,912,000

    = 33,011,712,000 bytes

The preflight-inclusive total
contains 18,480 validated frames.

## 10. Streaming Output Verification

The stability evaluation uses a
streaming comparison approach.

The hardware pipeline decodes
the input media and delivers
NV12 data to a comparison
consumer through a file
descriptor output sink.

The consumer compares the decoded
data with the expected repeated
reference sequence.

```mermaid
flowchart LR
    A["Encoded test stream"]
    B["GROTAXE MVX decoder"]
    C["NV12 output"]
    D["Streaming comparison"]
    E["Expected reference sequence"]
    F["Integrity result"]

    A --> B --> C --> D
    E --> D
    D --> F
```

The comparison procedure avoids
retaining all decoded raw video
as one large output file.

The acceptance verifies:

- Expected decoded byte count.
- Exact decoded frame content.
- Correct frame ordering.
- Complete expected output.
- Absence of unexpected trailing data.

The stability workload output is
evaluated byte-for-byte.

This differs from the frame-count
verification used during the
comparative throughput benchmarks.

The streaming comparison still
introduces processing and memory
access overhead.

The stability execution is not
used as an unrestricted hardware
throughput benchmark.

## 11. Resident Memory Behavior

Process resident set size is
observed during the principal
stability workloads.

RSS represents the resident memory
associated with the process.

It is not equivalent to the
complete physical memory usage
of the hardware decoder or kernel.

### Fixed-resolution workload

| RSS observation | Value |
|---|---:|
| Early sample | 79,600 KiB |
| Late sample | 79,600 KiB |
| Observed change | 0 KiB |

The selected early and late
samples show no observed
resident-memory increase.

This provides evidence of stable
process resident memory between
the reported observations.

### Dynamic-resolution workload

| RSS observation | Value |
|---|---:|
| Early sample | 84,280 KiB |
| Late sample | 84,292 KiB |
| Observed change | +12 KiB |
| Relative change | Approximately 0.014% |

The dynamic workload completes
140 hardware session transitions.

The observed resident-memory
increase between the reported
samples is 12 KiB.

The relative change is calculated as:

    12 / 84,280 * 100

    Approximately 0.014%

The result indicates a small
observed difference between
the selected control measurements.

The selected observations do
not independently establish
the absence of all transient
memory peaks or long-duration
memory growth.

### RSS comparison

```mermaid
xychart-beta
    title "Resident memory control samples"
    x-axis ["Fixed early", "Fixed late", "Dynamic early", "Dynamic late"]
    y-axis "RSS (MiB)" 0 --> 90
    bar [77.734, 77.734, 82.305, 82.316]
```

The chart represents discrete
control samples.

It is not a reconstructed
continuous time-series trace.

## 12. File Descriptor Behavior

The stability acceptance observes
the decoding process file
descriptor inventory.

The monitored process descriptor
count is 25 at the reported
stable observation points.

The accepted workload does not
show progressive descriptor
growth in the reported samples.

This process-wide descriptor
inventory is distinct from the
hardware-device-specific descriptor
checks performed during a
dynamic session transition.

### Descriptor categories

The validation distinguishes:

1. Total process file descriptors.
2. Matching hardware device descriptors.

The total process descriptor
count includes resources beyond
the hardware decoder itself.

The hardware transition checks
identify descriptors referring
to the corresponding device.

The expected device-specific
closure sequence requires two
matching descriptors before
closure and zero after closure.

The dynamic workload then
reopens the device under
the required conditions.

The observed descriptor behavior
supports successful resource
lifecycle management within
the evaluated test duration.

It does not prove that every
possible error-handling path
is free of descriptor retention.

## 13. CMA Allocation Recovery

The reference Linux environment
provides Contiguous Memory
Allocator infrastructure.

The configured CMA capacity is:

    393,216 kB

This corresponds to 384 MiB.

The available CMA memory value
can change during normal Linux
memory activity.

General memory caching can
affect the reported available
CMA capacity without indicating
a persistent hardware allocation.

The stability evaluation therefore
uses multiple resource observations.

### Available CMA observations

| Measurement | Value |
|---|---:|
| Minimum observed CmaFree | 370,088 kB |
| Final observed CmaFree | 370,432 kB |

The minimum and final values
describe observations within
the evaluated workload conditions.

They are not universal memory
requirements for the decoder.

### Named CMA area state

The inspected CMA area reports:

| Allocation property | Recorded value |
|---|---:|
| Allocation bitmap units | 98,304 |
| Order per bit | 0 |
| Used bitmap units | 2,360 |
| Maximum contiguous free units | 95,232 |

The observed baseline and final
allocation state match under
the accepted resource checks.

The allocation bitmap checksum
also matches its recorded
baseline.

This provides stronger evidence
of resource restoration than
comparison of CmaFree alone.

The validation does not infer
a universal absence of memory
fragmentation from these results.

The allocation state is a
snapshot of the observed
reference environment.

The product does not change
kernel CMA configuration.

## 14. DMA-BUF Resource Recovery

The Linux DMA-BUF resource
inventory is inspected as part
of the stability acceptance.

The observed DMA-BUF inventory
returns to its recorded baseline
after the accepted workloads.

In the evaluated resource
snapshots, the baseline and final
DMA-BUF object counts are zero.

The result confirms that no
additional DMA-BUF objects are
observed in the final checked
inventory.

This is a before-and-after
resource observation.

It does not mean that no
temporary DMA-BUF resources
can exist during decoding.

It also does not establish
zero-copy operation.

The validated decoding path
uses MMAP on the relevant
V4L2 queues.

Kernel-internal allocations and
resources outside the inspected
inventory require separate
evaluation.

## 15. Hardware Session Recovery

Repeated dynamic resolution
changes exercise hardware
session lifecycle management.

The principal dynamic workload
contains 140 accepted transitions.

Each accepted transition follows
the required lifecycle conditions.

```mermaid
flowchart TD
    A["Active decoding"]
    B["Drain accepted"]
    C["Stop queues and decoder task"]
    D["Verify matching device descriptors"]
    E["Close hardware session"]
    F["Verify zero remaining device descriptors"]
    G["Reopen hardware session"]
    H["Configure next format"]
    I["Continue decoding"]

    A --> B --> C --> D --> E --> F --> G --> H --> I
```

The transition checks evaluate
process-local hardware device
references.

The expected closure sequence is:

    2 matching descriptors -> 0 -> reopen

The decoder must preserve the
expected output of the preceding
video segment.

The next configuration must
continue processing the correct
reference frame sequence.

The accepted workload completes
the expected transition count
and exact output comparison.

The result demonstrates repeated
successful session lifecycle
behavior within the tested
dynamic sequence.

The release does not provide
a universal guarantee of
gapless display presentation
or transition latency.

## 16. Thermal Observations

The continuous stability workloads
use active fan cooling together
with copper heatsinks.

The reported temperature values
correspond to available CPU-cluster
thermal sensors.

### Fixed-resolution temperatures

| Sensor | Minimum | Mean | Maximum |
|---|---:|---:|---:|
| CPU cluster 0 | 36 C | 39.6 C | 43 C |
| CPU cluster 1 | 37 C | 40.2 C | 45 C |

### Dynamic-resolution temperatures

| Sensor | Minimum | Mean | Maximum |
|---|---:|---:|---:|
| CPU cluster 0 | 36 C | 39.1 C | 43 C |
| CPU cluster 1 | 36 C | 39.9 C | 44 C |

The highest observed CPU-cluster
sensor reading during the principal
stability workloads is 45 degrees
Celsius.

### Mean temperature comparison

```mermaid
xychart-beta
    title "Mean CPU-cluster temperatures"
    x-axis ["Fixed C0", "Fixed C1", "Dynamic C0", "Dynamic C1"]
    y-axis "Degrees Celsius" 0 --> 50
    bar [39.6, 40.2, 39.1, 39.9]
```

The reported values describe
the evaluated active-cooling
conditions.

The separate performance benchmark
campaign uses passive copper cooling.

The two test types differ in
workload pacing, duration and
cooling configuration.

Their temperatures are therefore
not directly comparable as a
controlled cooling effectiveness
experiment.

The observations do not measure
the VPU junction temperature
or establish energy consumption.

### Thermal safeguards

The project uses an 85-degree
Celsius test guard in the
applicable self-test procedure.

This threshold is an engineering
safeguard for test execution.

It is not a certified hardware
operating temperature limit.

The observed stability temperatures
are specific to the reference
hardware and cooling configuration.

## 17. Kernel and Decoder Error Inspection

The stability acceptance includes
inspection of relevant decoder
and kernel diagnostic information.

The inspection evaluates the
test execution interval rather
than automatically attributing
all previously recorded system
messages to the current workload.

Disqualifying error categories
include:

- Hardware MMU aborts.
- Relevant firmware processing errors.
- Hardware streaming failures.
- Unexpected drain failures.
- Invalid session lifecycle state.
- Excessive empty buffer returns.
- Relevant memory allocation failures.
- Kernel call traces and fatal errors.

The accepted principal workloads
complete without disqualifying
errors in the evaluated diagnostic
checks.

The exact decoded output and
resource recovery checks also
pass.

The absence of matching error
patterns is not a comprehensive
proof of driver correctness.

Unexpected kernel behavior outside
the inspected categories may
require additional investigation.

## 18. Stability Acceptance Criteria

The principal stability acceptance
requires successful completion
of both workloads.

| Acceptance criterion | Fixed | Dynamic |
|---|---|---|
| Expected execution duration | PASS | PASS |
| Expected frame count | PASS | PASS |
| Exact decoded byte output | PASS | PASS |
| Expected session transitions | PASS | PASS |
| Successful pipeline completion | PASS | PASS |
| Resource recovery | PASS | PASS |
| Relevant kernel inspection | PASS | PASS |
| Observed thermal conditions | PASS | PASS |

The dynamic workload additionally
requires the expected drain and
hardware session lifecycle behavior.

The accepted frame counts are:

    Fixed:   5,400 / 5,400

    Dynamic: 12,600 / 12,600

    Total:   18,000 / 18,000

The stability acceptance is based
on the combined functional,
resource and diagnostic evidence.

Successful pipeline termination
alone is not sufficient.

## 19. Relationship to Overall Validation

The principal stability workloads
contribute 18,000 exact-output
frames and 140 dynamic transitions
to the cumulative validation.

Including preflight acceptance:

| Metric | Principal workloads | With preflight |
|---|---:|---:|
| Decoding sessions | 2 | 4 |
| Validated frames | 18,000 | 18,480 |
| Dynamic transitions | 140 | 144 |
| Decoded bytes | 32,140,800,000 | 33,011,712,000 |
| Measured duration | 600.030 s | 610.011 s |

The complete validation campaign
contains 21,900 bit-exact frames
and 166 dynamic transitions.

The stability contributions are
already included in those totals.

They must not be added again
when reporting overall validation.

The comparative performance
campaign is accounted for
separately because it uses
frame-count verification during
timed runs.

See [Validation](VALIDATION.md).

## 20. Interpretation and Limitations

The stability evaluation provides
evidence of correct sustained
operation under the tested
workload conditions.

The observed resident-memory
behavior, descriptor state and
hardware allocation recovery
support successful repeated
hardware decoding.

The results must remain bounded
by the actual duration and
scope of the evaluation.

The project does not claim:

- Multi-hour endurance validation.
- Multi-day production reliability.
- Concurrent decoder reliability.
- Complete hardware failure recovery.
- Exhaustive malformed-media testing.
- Universal absence of memory leaks.
- Universal absence of descriptor leaks.
- Certified thermal operating limits.
- Guaranteed playback availability.

The stability evaluation uses
controlled synthetic media and
a representative dynamic format
sequence.

Different applications may
exercise additional driver,
buffering and multimedia
framework behavior.

The project does not provide
a production availability guarantee.

See [Limitations](LIMITATIONS.md).

## 21. Recommended Extended Evaluation

Applications requiring long-duration
or production operation should
perform additional workload-specific
acceptance.

Recommended evaluation areas
include:

- Multi-hour fixed-resolution decoding.
- Multi-hour dynamic-resolution decoding.
- Representative real-world media.
- Application-specific pipeline behavior.
- Memory-pressure conditions.
- Long-duration resource monitoring.
- Normal application restart recovery.
- Compatibility following system updates.
- Appropriate concurrent workload tests.
- Controlled power and thermal measurements.

These are recommended evaluation
directions, not completed v0.1.0
acceptance tests.

Extended tests should preserve
the distinction between decoded
output correctness, resource
recovery and performance.

When conducting additional tests,
record the exact hardware, software,
cooling conditions, workload
configuration and acceptance criteria.

## 22. Conclusion

GROTAXE MVX v0.1.0 demonstrates
successful bounded stability
acceptance on the validated
native RISC-V hardware platform.

The principal ten-minute evaluation
processes 18,000 byte-exact decoded
frames and approximately 32.14 GB
of decoded video data.

The dynamic workload completes
140 successful hardware session
transitions.

The reported fixed-resolution
resident-memory change is zero.

The reported dynamic-resolution
resident-memory change is 12 KiB.

The observed CMA allocation state
and DMA-BUF inventory recover to
their recorded baselines.

The evaluated thermal conditions
and relevant kernel checks
satisfy the applied acceptance
criteria.

These results support reliable
operation within the tested
release scope.

They establish a technical
foundation for further workload-
specific and extended stability
evaluation.

---

## Related Documentation

- [Validation](VALIDATION.md)
- [Architecture](ARCHITECTURE.md)
- [Hardware](HARDWARE.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Benchmarks](BENCHMARKS.md)
- [Achievements](ACHIEVEMENTS.md)
- [Compatibility](COMPATIBILITY.md)
- [Limitations](LIMITATIONS.md)
- [Troubleshooting](TROUBLESHOOTING.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
