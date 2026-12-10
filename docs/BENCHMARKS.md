# GROTAXE MVX — Performance Benchmarks

**Native RISC-V Hardware Decoding Performance and CPU Offloading**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Executive summary](#1-executive-summary)
- [Benchmark objectives](#2-benchmark-objectives)
- [Reference platform](#3-reference-platform)
- [Benchmark workloads](#4-benchmark-workloads)
- [Comparison architecture](#5-comparison-architecture)
- [Decoding throughput](#6-decoding-throughput)
- [Decoding speedup](#7-decoding-speedup)
- [Accumulated CPU time](#8-accumulated-cpu-time)
- [CPU utilization](#9-cpu-utilization)
- [Full HD performance](#10-full-hd-performance)
- [High Profile and B-frames](#11-high-profile-and-b-frames)
- [Thermal observations](#12-thermal-observations)
- [Resource recovery](#13-resource-recovery)
- [Performance interpretation](#14-performance-interpretation)
- [Benchmark validity](#15-benchmark-validity)
- [Public benchmark data](#16-public-benchmark-data)
- [Conclusion](#17-conclusion)

---

## 1. Executive Summary

GROTAXE MVX provides a hardware-accelerated H.264 decoding
path through the GStreamer multimedia framework on the
validated native RISC-V platform.

The comparative benchmark campaign evaluates software
decoding against the Linlon MVX hardware decoding path.

Across five evaluated scenarios, the hardware decoding
implementation demonstrates higher decoding throughput
and lower accumulated CPU execution time.

| Performance indicator | Measured result |
|---|---:|
| Maximum decoding speedup | 4.05x |
| Maximum CPU time reduction | 90.18% |
| Mean CPU time reduction | 79.05% |
| Highest median decoding throughput | 143.39 FPS |
| Full HD 60 FPS scenario throughput | 111.44 FPS |
| Benchmark scenarios | 5 |
| Repetitions per decoder per scenario | 3 |
| Total measured runs | 30 |
| Total counted decoded frames | 2,520 |

The maximum results refer to individual measured scenarios.

The mean CPU time reduction is an unweighted arithmetic
mean across the five scenario-level results.

The benchmark results describe the evaluated decoder
implementation and complete GStreamer decoding paths.

They do not represent guaranteed performance for all
applications or media streams.

## 2. Benchmark Objectives

The performance evaluation investigates two primary questions.

First, whether the hardware decoding path improves the
rate at which a representative H.264 stream can be decoded.

Second, whether hardware decoding reduces the accumulated
CPU execution time required to process equivalent media.

The benchmark design distinguishes decoding throughput
from CPU utilization and functional output correctness.

The principal measurements are:

- Decoded frame throughput.
- Relative decoding speedup.
- Accumulated CPU execution time.
- Relative CPU time reduction.
- Average process CPU utilization.
- Thermal observations.
- Hardware resource recovery.

Functional output correctness is established separately
through byte-for-byte reference comparison.

## 3. Reference Platform

| Component | Benchmark configuration |
|---|---|
| Hardware platform | Orange Pi RV2 |
| Processor | Ky X1 |
| CPU architecture | RISC-V64 |
| CPU cores | 8 |
| CPU frequency | Fixed at 1.6 GHz |
| CPU governor | userspace |
| System memory | 8 GB LPDDR4X |
| Configured CMA | 384 MiB |
| Hardware decoder | Linlon MVX |
| Operating system | Ubuntu 24.04.5 LTS |
| Kernel | 6.6.63-ky |
| GStreamer | 1.24.2 |
| Cooling | Passive copper heatsinks |
| Active cooling fan | Not used during comparative benchmarks |
| Codec | H.264 |
| Decoded output | NV12 |
| Hardware queue modes | MMAP |
| Output sink | Non-rendering fakesink |
| Raw output disk writes | Disabled |

The fixed CPU frequency is a benchmark environment
configuration rather than a setting applied by
GROTAXE MVX.

The hardware decoder and software reference operate on
the same physical platform.

Additional hardware information is available in
[Hardware Reference](HARDWARE.md).

## 4. Benchmark Workloads

Five representative H.264 workloads are evaluated.

| Scenario | Resolution | Input FPS | Frames per run |
|---|---|---:|---:|
| HD30 | 1280x720 | 30 | 60 |
| HD60 | 1280x720 | 60 | 120 |
| FHD30 | 1920x1080 | 30 | 60 |
| FHD60 | 1920x1080 | 60 | 120 |
| FHD High Profile + B-frames | 1920x1080 | 30 | 60 |

Each workload is processed three times by the software
decoder and three times by the hardware decoder.

The benchmark campaign therefore contains 30 measured
executions.

Each decoding path processes 1,260 counted frames across
its 15 measured executions.

The combined benchmark frame count is 2,520.

The evaluated workloads are representative synthetic
video streams, rather than a comprehensive multimedia
conformance corpus.

The input frame rate describes the encoded media.

The benchmark output sink is not synchronized to
real-time presentation, allowing the decoder to process
frames as quickly as the pipeline permits.

## 5. Comparison Architecture

The software and hardware decoding paths use equivalent
encoded input and NV12 output.

### Software decoding

```mermaid
flowchart LR
    A["H.264 input"] --> B["h264parse"]
    B --> C["avdec_h264"]
    C --> D["videoconvert"]
    D --> E["NV12 output"]
    E --> F["fakesink"]
```

### Hardware decoding

```mermaid
flowchart LR
    A["H.264 input"] --> B["h264parse"]
    B --> C["GROTAXE MVX"]
    C --> D["Linlon MVX VPU"]
    D --> E["NV12 output"]
    E --> F["fakesink"]
```

The software pipeline includes the required conversion
to NV12.

The hardware pipeline obtains the validated NV12 output
through the V4L2 decoding interface.

The hardware comparison therefore measures an operational
multimedia decoding path rather than an isolated codec
microbenchmark.

Both paths use non-rendering output.

Decoded raw video is not written to disk during the
comparative benchmark runs.

This removes raw-output storage writes from the measured
workload, although input reads and normal operating-system
activity can still influence execution time.

## 6. Decoding Throughput

The following values represent the reported median
throughput across three executions of each scenario.

| Scenario | Software FPS | Hardware FPS |
|---|---:|---:|
| HD30 | 41.91 | 103.28 |
| HD60 | 55.32 | 143.39 |
| FHD30 | 26.49 | 93.55 |
| FHD60 | 31.00 | 111.44 |
| FHD High Profile + B-frames | 22.44 | 90.88 |

### Throughput visualization

Each bar is a scenario-level median.

The chart uses rounded integer values for visualization.
The table above contains the reported decimal measurements.

```mermaid
xychart-beta
    title "Decoding throughput: software vs hardware"
    x-axis ["HD30", "HD60", "FHD30", "FHD60", "High-B"]
    y-axis "Frames per second" 0 --> 160
    bar [42, 55, 26, 31, 22]
    bar [103, 143, 94, 111, 91]
```

The first series represents software decoding.

The second series represents GROTAXE MVX hardware decoding.

Hardware decoding exceeds software decoding throughput
in all five evaluated scenarios.

The highest measured median throughput is 143.39 FPS
in the HD60 workload.

This value is a measured pipeline throughput and not
a physical maximum specification for the VPU.

## 7. Decoding Speedup

Relative decoding speedup is defined as hardware throughput
divided by software throughput.

| Scenario | Reported speedup |
|---|---:|
| HD30 | 2.464x |
| HD60 | 2.592x |
| FHD30 | 3.532x |
| FHD60 | 3.595x |
| FHD High Profile + B-frames | 4.049x |

### Relative speedup visualization

```mermaid
xychart-beta
    title "Relative decoding speedup"
    x-axis ["HD30", "HD60", "FHD30", "FHD60", "High-B"]
    y-axis "Speedup factor" 0 --> 5
    bar [2.464, 2.592, 3.532, 3.595, 4.049]
```

A speedup of 1.0x represents equal throughput.

A speedup greater than 1.0x represents a throughput
advantage for the hardware decoding path.

The maximum observed speedup is approximately 4.05x.

All five measured scenarios demonstrate a speedup
greater than 2.4x.

The reported precision follows the benchmark summary.
Recalculating ratios from independently rounded table
values may produce small numerical differences.

## 8. Accumulated CPU Time

Accumulated CPU time measures processor execution time
consumed by the measured process and accounted execution.

It is represented by:

    CPU time = user time + system time

Unlike elapsed wall-clock time, accumulated CPU time
can exceed the duration of a workload when multiple
CPU cores execute its tasks concurrently.

### Comparative CPU time

| Scenario | Software CPU time | Hardware CPU time | Reduction |
|---|---:|---:|---:|
| HD30 | 2.812 s | 0.818 s | 70.91% |
| HD60 | 4.615 s | 1.344 s | 70.88% |
| FHD30 | 5.238 s | 0.978 s | 81.33% |
| FHD60 | 9.801 s | 1.769 s | 81.95% |
| FHD High Profile + B-frames | 8.904 s | 0.875 s | 90.18% |

### CPU time reduction visualization

```mermaid
xychart-beta
    title "Accumulated CPU time reduction"
    x-axis ["HD30", "HD60", "FHD30", "FHD60", "High-B"]
    y-axis "Reduction (%)" 0 --> 100
    bar [70.91, 70.88, 81.33, 81.95, 90.18]
```

The hardware decoding path reduces CPU execution time
in every evaluated scenario.

The strongest reduction is observed in the Full HD
High Profile workload containing B-frames.

### Mean CPU time reduction

The unweighted arithmetic mean of the five reported
scenario-level reductions is:

```text
(70.91 + 70.88 + 81.33 + 81.95 + 90.18) / 5

= 79.05%
```

This gives equal importance to each evaluated scenario.

It is not a frame-weighted, runtime-weighted or
application-specific estimate.

It must not be interpreted as a guaranteed reduction
in total system CPU usage.

## 9. CPU Utilization

CPU utilization and accumulated CPU time are related,
but they represent different performance properties.

The process CPU utilization scale uses 100 percent
to represent the execution capacity of one logical CPU.

On an eight-core system, multithreaded process CPU
utilization can exceed 100 percent.

### Reported CPU utilization

| Scenario | Software CPU | Hardware CPU |
|---|---:|---:|
| HD30 | 196.39% | 140.27% |
| HD60 | 215.20% | 160.58% |
| FHD30 | 229.22% | 146.48% |
| FHD60 | 252.69% | 163.36% |
| FHD High Profile + B-frames | 333.51% | 138.31% |

The following table normalizes the reported process CPU
utilization to the theoretical aggregate capacity of
the eight logical CPUs.

| Scenario | Software share of eight-core capacity | Hardware share |
|---|---:|---:|
| HD30 | 24.55% | 17.53% |
| HD60 | 26.90% | 20.07% |
| FHD30 | 28.65% | 18.31% |
| FHD60 | 31.59% | 20.42% |
| FHD High Profile + B-frames | 41.69% | 17.29% |

This normalization does not measure total system
utilization.

It does not include unrelated applications or services.

The hardware path still consumes CPU resources for:

- Encoded-stream parsing.
- GStreamer pipeline management.
- Device operations.
- Buffer handling.
- Memory access.
- Process scheduling.
- Session management.

Hardware decoding is CPU offloading, not elimination
of all CPU involvement.

The scenario-level CPU utilization and CPU time results
are reported separately.

Ratios calculated from rounded aggregate metrics need
not exactly match separately summarized measurements.

## 10. Full HD Performance

The Full HD scenarios demonstrate substantial
performance advantages.

### Full HD 30 FPS

| Metric | Software | Hardware |
|---|---:|---:|
| Throughput | 26.49 FPS | 93.55 FPS |
| CPU time | 5.238 s | 0.978 s |
| CPU utilization | 229.22% | 146.48% |

Observed decoding speedup: approximately 3.53x.

Observed CPU time reduction: 81.33%.

### Full HD 60 FPS

| Metric | Software | Hardware |
|---|---:|---:|
| Throughput | 31.00 FPS | 111.44 FPS |
| CPU time | 9.801 s | 1.769 s |
| CPU utilization | 252.69% | 163.36% |

Observed decoding speedup: approximately 3.60x.

Observed CPU time reduction: 81.95%.

The software decoding throughput in the evaluated
Full HD 60 FPS scenario is below the encoded frame rate.

The hardware decoding throughput exceeds the encoded
frame rate under the measured non-rendering conditions.

This demonstrates decoding performance headroom for
that specific workload.

It does not independently establish real-time playback,
display synchronization or end-to-end video latency.

Additional application stages can introduce further
processing overhead.

## 11. High Profile and B-frames

The Full HD High Profile workload contains B-frames.

This scenario exercises a stream structure involving
frame reordering and inter-frame dependencies.

The results are:

| Metric | Software | Hardware |
|---|---:|---:|
| Throughput | 22.44 FPS | 90.88 FPS |
| CPU time | 8.904 s | 0.875 s |
| CPU utilization | 333.51% | 138.31% |

The hardware path achieves the highest relative speedup
and CPU time reduction within the benchmark set.

The measured improvements are:

- Decoding speedup of approximately 4.05x.
- Accumulated CPU time reduction of 90.18%.

The results demonstrate effective hardware offloading
for the tested High Profile stream structure.

They do not establish exhaustive performance coverage
for all High Profile levels, reference-frame counts,
bitrates or encoding configurations.

The corresponding functional tests include exact
decoded-output comparisons.

## 12. Thermal Observations

The comparative performance benchmarks were conducted
using passive copper heatsinks.

No active cooling fan was used during this benchmark
series.

The observed peak CPU-cluster sensor readings were:

| Decoder path | Peak sensor reading |
|---|---:|
| Software decoding | 61 degrees Celsius |
| Hardware decoding | 58 degrees Celsius |

These values are observations from the measured
workloads.

They do not independently establish differences in
electrical power consumption, energy use or VPU
junction temperature.

The project does not include a controlled power
measurement campaign.

The separate continuous stability evaluation uses
active fan cooling and different execution conditions.

Its temperature observations must not be directly
compared with the passive benchmark measurements
as a controlled cooling-system experiment.

See [Stability](STABILITY.md).

## 13. Resource Recovery

The measured benchmark executions include hardware
resource recovery checks.

The observed CMA allocation state and DMA-BUF
inventory are used to evaluate resource restoration.

All 30 benchmark executions completed successfully
under the applied benchmark acceptance criteria.

The decoded frame counts matched the expected
workload lengths.

Relevant resource and kernel checks also passed.

The comparative benchmark uses frame-count
verification rather than byte-for-byte comparison
of every decoded frame in every timed run.

Exact output correctness is established by the
separate functional validation campaign.

The cumulative validation campaign contains 21,900
byte-exact validated frames and 166 successful
dynamic session transitions.

See [Validation](VALIDATION.md) for the corresponding
functional evidence.

## 14. Performance Interpretation

The observed results demonstrate practical benefits
of the validated hardware decoding path.

### Processing capacity

Higher decoding throughput can make additional
multimedia workloads feasible on the reference
platform.

### CPU resource availability

Lower CPU execution time can reduce the processing
work required for a given decoding task.

This can create opportunities for other application
workloads to use the available CPU capacity.

Actual concurrent application performance requires
separate measurement.

### Hardware specialization

The measurements illustrate the advantage of using
a specialized video processing unit for the tested
codec operations.

The CPU remains responsible for the surrounding
multimedia execution environment.

### Measurement boundaries

The benchmark results must not be interpreted as:

- Universal hardware decoder performance.
- Guaranteed real-time playback.
- A 90.18% reduction in electrical power.
- A 90.18% reduction in whole-system CPU usage.
- Verified end-to-end zero-copy operation.
- GPU acceleration performance.
- Maximum physical VPU throughput.
- Guaranteed performance under concurrent workloads.

## 15. Benchmark Validity

The performance campaign uses:

- The same reference hardware platform.
- Equivalent input streams for both decoding paths.
- Matching NV12 output requirements.
- Explicit hardware and software decoder selection.
- Non-rendering output sinks.
- Three measured repetitions per decoder and scenario.
- Decoded frame-count verification.
- Resource recovery checks.
- Relevant kernel error inspection.

The reported elapsed execution measurements include
GStreamer process startup and completion overhead.

The measurements are not isolated hardware cycle
counts.

The number of repetitions supports a basic repeated-run
comparison, but does not establish a comprehensive
statistical confidence interval.

The benchmark data is specific to the evaluated
software environment and workload configurations.

See [Test Methodology](TEST_METHODOLOGY.md) for further
measurement details.

## 16. Public Benchmark Data

The machine-readable scenario-level benchmark summary
is available at:

[tests/benchmarks.tsv](../tests/benchmarks.tsv)

The dataset provides:

- Scenario identifier.
- Input dimensions.
- Encoded input frame rate.
- Frames per measured run.
- Repetition count.
- Software decoding throughput.
- Hardware decoding throughput.
- Relative speedup.
- Software CPU time.
- Hardware CPU time.
- CPU time reduction.
- Software process CPU utilization.
- Hardware process CPU utilization.

The public dataset contains summarized benchmark
measurements rather than all individual execution traces.

The original encoded test files, raw decoded media and
per-run diagnostic logs are not bundled with this release.

The documented test methodology supports independent
evaluation using equivalent synthetic workloads.

A newly generated stream may differ from the original
benchmark input and therefore produce different results.

## 17. Conclusion

GROTAXE MVX demonstrates a substantial improvement in
H.264 decoding throughput on the validated native
RISC-V platform.

The results establish that the existing Linlon MVX
hardware decoder can provide practical multimedia
performance benefits when the required userspace
compatibility mechanisms are available.

Across all five benchmark scenarios, GROTAXE MVX
improves throughput and reduces CPU execution time.

The strongest measured result reaches approximately
4.05x decoding speedup and 90.18% CPU time reduction.

These results demonstrate the value of hardware and
software interoperability engineering for embedded
Linux and RISC-V multimedia applications.

---

## Related Documentation

- [Product Overview](OVERVIEW.md)
- [Architecture](ARCHITECTURE.md)
- [Hardware](HARDWARE.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Achievements](ACHIEVEMENTS.md)
- [Validation](VALIDATION.md)
- [Stability](STABILITY.md)
- [Limitations](LIMITATIONS.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
