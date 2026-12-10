# GROTAXE MVX — Public Validation Data

Version: 0.1.0  
Developer: GROTAXE

This directory contains machine-readable summaries of
the GROTAXE MVX validation and performance campaigns.

The datasets describe the validated release
implementation and its final packaged distribution.

They do not constitute a complete automated
test harness.

## Dataset inventory

| File | Description |
|---|---|
| [benchmarks.tsv](benchmarks.tsv) | Comparative decoder performance summary |
| [validation.tsv](validation.tsv) | Final packaged distribution hardware acceptance |

Both datasets use tab-separated values.

## Performance dataset

The performance dataset contains five workload
scenarios and eight measured or derived performance
metrics for each scenario.

Each scenario contains three measured repetitions
per decoder.

| Column | Description |
|---|---|
| scenario | Public workload identifier |
| width | Encoded video width in pixels |
| height | Encoded video height in pixels |
| input_fps | Encoded input frame rate |
| frames_per_run | Expected decoded frames per execution |
| runs_per_decoder | Repetition count for each decoder |
| software_fps | Median software decoding throughput |
| hardware_fps | Median hardware decoding throughput |
| speedup | Relative hardware decoding speedup |
| software_cpu_time_s | Reported software CPU execution time |
| hardware_cpu_time_s | Reported hardware CPU execution time |
| cpu_time_reduction_pct | Relative CPU time reduction |
| software_cpu_load_pct | Reported software process CPU utilization |
| hardware_cpu_load_pct | Reported hardware process CPU utilization |

The dataset contains scenario-level summaries,
not individual execution records.

The CPU utilization scale uses 100 percent for
one fully occupied logical CPU.

CPU execution time and CPU utilization are
different measurements.

The performance campaign contains:

- Five comparative scenarios.
- Three repetitions per decoder and scenario.
- 30 measured runs.
- 2,520 counted decoded frames.

The throughput benchmarks verify decoded frame
counts rather than performing a complete
byte-for-byte comparison during every timed run.

## Final distribution validation dataset

The final package acceptance dataset contains
three hardware decoding scenarios.

| Column | Description |
|---|---|
| Test | Workload identifier |
| Frames | Validated decoded frame count |
| Bytes | Exact decoded output byte count |
| Transitions | Validated dynamic session transition count |
| Status | Functional acceptance result |

The dataset represents the final packaged
distribution hardware acceptance.

It contains:

- 300 byte-exact validated frames.
- 561,254,400 decoded bytes.
- Two dynamic session transitions.
- Three successful test executions.

The dataset does not represent every test
executed during the overall validation campaign.

## Cumulative validation

The complete functional validation campaign
contains:

| Metric | Result |
|---|---:|
| Bit-exact decoded frames | 21,900 |
| Successful dynamic transitions | 166 |
| Frame-exact sessions | 37 |
| Full regression scenarios | 12 |
| Full regression frames | 1,200 |
| Principal stability frames | 18,000 |
| Principal stability duration | 600.030 seconds |

The cumulative totals include repeated
workloads and deployment acceptance.

The final distribution validation data
is included in these totals.

Performance benchmark frame counts are
accounted for separately.

## Reading the datasets

The TSV files can be opened in a
spreadsheet application or parsed
using standard programming tools.

For example, the following Python 3
code reads the performance dataset:

```python
import csv

with open("benchmarks.tsv", newline="") as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))

for row in rows:
    print(
        row["scenario"],
        row["software_fps"],
        row["hardware_fps"],
        row["speedup"],
    )
```

Run the example from this directory.

## Independent testing

The release provides documented methods
for:

- Synthetic H.264 workload generation.
- Software reference generation.
- Hardware output comparison.
- Fixed-resolution testing.
- Dynamic-resolution testing.
- Decoding performance measurement.
- Hardware resource verification.

The original complete test corpus,
individual diagnostic logs and internal
test orchestration are not distributed.

Independent evaluation should use
equivalent media configurations and
record its own execution conditions.

The public experimental summaries are
project-generated engineering evidence.

They are not independent third-party
certification.

## Documentation

- [Test Methodology](../docs/TEST_METHODOLOGY.md)
- [Benchmarks](../docs/BENCHMARKS.md)
- [Validation](../docs/VALIDATION.md)
- [Stability](../docs/STABILITY.md)
- [Hardware](../docs/HARDWARE.md)
- [Compatibility](../docs/COMPATIBILITY.md)
- [Limitations](../docs/LIMITATIONS.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
