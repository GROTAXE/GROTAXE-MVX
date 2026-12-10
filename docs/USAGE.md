# GROTAXE MVX — Usage Guide

**Command-Line Interface, Hardware Decoding and Application Integration**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Usage overview](#1-usage-overview)
- [Command reference](#2-command-reference)
- [Version and build information](#3-version-and-build-information)
- [Integrity verification](#4-integrity-verification)
- [Runtime compatibility check](#5-runtime-compatibility-check)
- [System diagnostics](#6-system-diagnostics)
- [Decoder inspection](#7-decoder-inspection)
- [Application execution](#8-application-execution)
- [Functional self-test](#9-functional-self-test)
- [Test-stream preparation](#10-test-stream-preparation)
- [Software reference generation](#11-software-reference-generation)
- [Hardware decoding examples](#12-hardware-decoding-examples)
- [Dynamic resolution testing](#13-dynamic-resolution-testing)
- [Performance evaluation](#14-performance-evaluation)
- [Runtime isolation](#15-runtime-isolation)
- [Logging and diagnostics](#16-logging-and-diagnostics)
- [Application integration](#17-application-integration)
- [Operational recommendations](#18-operational-recommendations)

---

## 1. Usage Overview

GROTAXE MVX provides a command-line
interface for configuring and verifying
the hardware decoding runtime.

The CLI is responsible for:

- Native plugin integrity verification.
- Platform compatibility checks.
- Hardware device access checks.
- Process-local GStreamer configuration.
- Private registry management.
- Decoder registration verification.
- Application execution.
- Functional decoding self-tests.

The CLI does not implement a separate
video codec.

The native GStreamer compatibility
plugin performs the device-specific
userspace integration.

The validated hardware path uses:

```text
H.264 -> Linlon MVX hardware decoder -> NV12
```

The validated memory mode is MMAP.

The runtime is designed for native
Linux riscv64 and GStreamer 1.24.2.

### Command path

Examples in this document use the
`MVX` shell variable to identify the
installed command.

For a dedicated installation:

```bash
MVX="$HOME/.grotaxe-mvx/bin/grotaxe-mvx"
```

For the default installation:

```bash
MVX="$HOME/.local/bin/grotaxe-mvx"
```

Use the command path appropriate
to the actual installation.

If the CLI is available in PATH:

```bash
MVX=$(command -v grotaxe-mvx)
```

Verify:

```bash
"$MVX" --version
```

## 2. Command Reference

| Command | Purpose |
|---|---|
| --help | Display command usage |
| --version | Display product version |
| --build-info | Display native binary information |
| verify | Verify plugin integrity |
| check | Validate runtime compatibility |
| doctor | Display system and runtime diagnostics |
| inspect | Inspect the registered hardware decoder |
| run | Execute an application with the configured environment |
| self-test | Decode a test stream and verify reference output |

### General command structure

```text
grotaxe-mvx COMMAND [ARGUMENTS]
```

### Application execution

```text
grotaxe-mvx run -- PROGRAM [ARGUMENTS]
```

### Functional self-test

```text
grotaxe-mvx self-test INPUT.h264 REFERENCE.nv12
```

The installed CLI help is the
authoritative reference for accepted
command arguments.

```bash
"$MVX" --help
```

## 3. Version and Build Information

### Product version

```bash
"$MVX" --version
```

Expected version:

```text
GROTAXE MVX 0.1.0
```

### Native binary information

```bash
"$MVX" --build-info
```

The command displays information
about the native artifact.

Relevant properties include:

| Property | Value |
|---|---|
| Architecture | riscv64 |
| ABI | LP64D |
| GStreamer | 1.24.2 |
| Codec | H.264 |
| Output | NV12 |
| Memory mode | MMAP |

The distributed native plugin
has the following SHA-256 digest:

```text
417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40
```

Build information identifies the
native artifact.

It does not independently verify
hardware decoding functionality.

## 4. Integrity Verification

```bash
"$MVX" verify
```

The command compares the installed
native plugin against the expected
SHA-256 digest.

Successful verification confirms
that the plugin matches the
distributed reference artifact.

A native binary checksum mismatch
must not be ignored.

The runtime checksum check is
distinct from the complete package
inventory verification performed
by the installation manager.

For complete installed-package
verification, use the package's
SHA256SUMS file.

For example:

```bash
PREFIX="$HOME/.grotaxe-mvx"

(
    cd "$PREFIX/lib/grotaxe-mvx"
    sha256sum -c SHA256SUMS
)
```

Use the actual installation prefix.

## 5. Runtime Compatibility Check

```bash
"$MVX" check
```

The runtime check validates the
required environment before
application execution.

Successful output includes
confirmation of:

- Linux riscv64.
- GStreamer 1.24.2.
- Device access.
- Hardware decoder registration.
- Correct plugin selection.

The command also identifies the
selected plugin and private registry.

The first execution may create
the private registry.

Subsequent executions can reuse
the generated registry when
the runtime identity remains
compatible.

A successful check confirms
runtime preparation.

It does not replace a functional
decoding test.

## 6. System Diagnostics

```bash
"$MVX" doctor
```

The diagnostic command provides
additional information about
the runtime environment.

The information can include:

- Operating system.
- Kernel version.
- CPU architecture.
- C library.
- GStreamer version.
- Native plugin.
- Dynamic library dependencies.
- Hardware device identification.
- User and device permissions.
- Available memory.
- CMA memory.
- Thermal sensor readings.
- Registered decoder capabilities.

The diagnostic output is intended
for compatibility investigation.

It can contain local paths and
system-specific information.

Review diagnostic output before
sharing it publicly.

For local logging:

```bash
umask 077

"$MVX" doctor > mvx-doctor.log 2>&1
```

Use a new private working directory
when saving diagnostic information.

## 7. Decoder Inspection

```bash
"$MVX" inspect
```

The command inspects the hardware
decoder registered through the
configured runtime.

The expected decoder factory is:

```text
v4l2h264dec
```

The validated factory rank is
Primary + 1, corresponding to 257.

The selected plugin is:

```text
video4linux2
```

Inspect the filename field:

```bash
"$MVX" inspect | grep -E \
    'Filename|Rank|Long-name|Description'
```

The filename should identify the
installed GROTAXE MVX plugin.

### Validated media capabilities

| Direction | Media configuration |
|---|---|
| Decoder input | video/x-h264 |
| Stream format | byte-stream |
| Alignment | au |
| Decoder output | video/x-raw |
| Pixel format | NV12 |

Advertised decoder capabilities
may include additional profiles
or levels.

Only configurations covered by
functional validation are claimed
as validated release capabilities.

See [Compatibility](COMPATIBILITY.md).

## 8. Application Execution

The `run` command prepares the
GStreamer runtime environment
and executes the selected program.

```bash
"$MVX" run -- gst-inspect-1.0 v4l2h264dec
```

The `--` separator distinguishes
the GROTAXE MVX command arguments
from the application command.

The requested application runs
with the permissions of the
executing user.

No privilege escalation is
performed by the CLI.

Application exit status is
preserved.

For example:

```bash
if "$MVX" run -- bash -c 'exit 42'; then
    echo "Application returned success"
else
    printf 'Application exit status: %s\n' "$?"
fi
```

After successful runtime preparation,
the example returns status 42.

The CLI does not convert an
application failure into success.

Applications launched without
the configured environment can
continue using the original
system GStreamer installation.

## 9. Functional Self-Test

The self-test compares hardware
decoded output against a known
reference byte stream.

Syntax:

```bash
"$MVX" self-test sample.h264 reference.nv12
```

Required inputs:

| Input | Description |
|---|---|
| sample.h264 | H.264 elementary stream |
| reference.nv12 | Matching decoded NV12 frames |

The reference file must correspond
to exactly the same encoded stream.

The self-test checks the runtime
environment and relevant hardware
test preconditions.

The reference implementation uses
a bounded decoding pipeline and
a byte-for-byte output comparison.

It does not need to save a
second complete decoded video file
for the hardware comparison.

### Test safeguards

The v0.1.0 self-test includes:

- Available CMA threshold of 160 MiB.
- Thermal precondition checks.
- A configured 85-degree Celsius thermal guard.
- A bounded pipeline execution period.
- Hardware-output comparison against the supplied reference.

The decoding pipeline timeout is
30 seconds, with an additional
termination grace period.

These safeguards apply to the
self-test operation.

They do not establish universal
hardware limits.

They are not automatically enforced
for every arbitrary application
executed through `run`.

A short reference stream is
recommended.

Long media files may exceed the
self-test execution limit even
when hardware decoding is functional.

Successful comparison establishes
correct output for the supplied
test stream.

## 10. Test-Stream Preparation

A synthetic H.264 elementary stream
provides a convenient initial
validation workload.

The following example uses FFmpeg
with the libx264 encoder.

This encoder is used only to
generate test media.

It does not represent hardware
video encoding provided by
GROTAXE MVX.

### Create an isolated working directory

```bash
TESTDIR=$(mktemp -d)

cd "$TESTDIR"
```

### Generate a 60-frame sample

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

The generated test configuration is:

| Parameter | Value |
|---|---|
| Codec | H.264 |
| Profile | Baseline |
| Resolution | 640 x 384 |
| Input frame rate | 30 FPS |
| Frames | 60 |
| B-frames | Disabled |
| Encoded stream | Elementary H.264 |

The exact encoded file may vary
between FFmpeg and encoder versions.

Generate a matching reference
for each newly generated stream.

Do not compare a newly encoded
sample against an unrelated
reference file.

### Optional input inspection

```bash
ffprobe \
    -v error \
    -select_streams v:0 \
    -count_frames \
    -show_entries stream=codec_name,profile,width,height,nb_read_frames \
    -of default=noprint_wrappers=1 \
    sample.h264
```

The optional FFmpeg utilities
must be available on the target
system.

## 11. Software Reference Generation

Create the decoded NV12 reference
using the standard software
GStreamer decoder.

```bash
gst-launch-1.0 -q \
    filesrc location=sample.h264 \
    ! h264parse \
    ! avdec_h264 \
    ! videoconvert \
    ! video/x-raw,format=NV12,width=640,height=384 \
    ! filesink location=reference.nv12 sync=false
```

Run the command in the new
test directory created above.

The reference-generation operation
writes raw decoded video to disk.

NV12 uses an 8-bit luma plane
and interleaved chroma samples.

For tightly packed NV12 output
with the dimensions used in
this example:

```text
Frame size = width * height * 3 / 2
```

Expected reference size:

```text
640 * 384 * 3 / 2 * 60 = 22,118,400 bytes
```

Verify:

```bash
stat -c '%s bytes' reference.nv12

test "$(stat -c %s reference.nv12)" -eq 22118400
```

The frame-size calculation assumes
the expected packed reference layout.

Other pipelines or dimensions can
introduce alignment and stride
considerations.

The accepted test configuration
uses matching NV12 output layouts.

### Run hardware validation

```bash
"$MVX" self-test sample.h264 reference.nv12
```

The expected result is a successful
byte-exact comparison.

If the output differs, investigate
the input, reference format and
hardware runtime before continuing.

## 12. Hardware Decoding Examples

### 12.1 Basic non-rendering pipeline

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

This pipeline explicitly selects
the hardware decoder.

The output sink discards the
decoded frames without rendering
or writing raw video to disk.

The pipeline is suitable for
basic functional execution and
throughput-oriented investigation.

Successful execution alone does
not establish byte-exact output.

Use the self-test for reference
comparison.

### 12.2 Decode to a raw NV12 file

Use a new output filename to
avoid replacing existing media.

```bash
"$MVX" run -- \
    gst-launch-1.0 \
    filesrc location=sample.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12,width=640,height=384 \
    ! filesink location=hardware.nv12 sync=false
```

Compare the two output files:

```bash
sha256sum reference.nv12 hardware.nv12

cmp reference.nv12 hardware.nv12 &&
    echo "Bit-exact output match"
```

A successful `cmp` result confirms
that the two files are identical
byte-for-byte.

Raw video files contain no general
container-level metadata.

Their dimensions and pixel format
must be known separately.

### 12.3 Full HD decoding

For a compatible Full HD H.264
elementary stream:

```bash
"$MVX" run -- \
    gst-launch-1.0 \
    filesrc location=sample-1080p.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12,width=1920,height=1080 \
    ! fakesink sync=false
```

The fixed output dimensions are
appropriate only when the input
stream uses the matching
resolution.

A stream containing resolution
changes requires a different
negotiation configuration.

### 12.4 Software decoding control

The corresponding software
decoding path is:

```bash
gst-launch-1.0 \
    filesrc location=sample.h264 \
    ! h264parse \
    ! avdec_h264 \
    ! videoconvert \
    ! video/x-raw,format=NV12 \
    ! fakesink sync=false
```

This control pipeline does not
use the MVX hardware decoder.

It can be used to compare
software decoding behavior.

For performance comparisons,
use the same input file, output
format and sink conditions.

## 13. Dynamic Resolution Testing

GROTAXE MVX supports the validated
dynamic H.264 transition sequence:

```text
1280x720 -> 1920x1080 -> 1280x720
```

The reference dynamic workload
contains three segments with
60 frames per segment.

The decoder performs controlled
hardware session transitions
between the configurations.

### Dynamic decoding pipeline

```bash
"$MVX" run -- \
    gst-launch-1.0 \
    filesrc location=dynamic.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12 \
    ! fakesink sync=false
```

The output caps intentionally
do not force a fixed width
or height.

This allows downstream format
negotiation to follow the
decoded stream configuration.

The input must be a correctly
prepared dynamic H.264 stream.

Do not assume that concatenating
arbitrary media files creates
a valid dynamic elementary stream.

### Dynamic reference verification

```bash
"$MVX" self-test dynamic.h264 dynamic-reference.nv12
```

For the validated three-segment
reference workload, the expected
packed NV12 output is:

| Segment | Frames | Reference bytes |
|---|---:|---:|
| 1280x720 | 60 | 82,944,000 |
| 1920x1080 | 60 | 186,624,000 |
| 1280x720 | 60 | 82,944,000 |
| Total | 180 | 352,512,000 |

The cumulative output must
preserve the correct frame
sequence across both transitions.

Reference files for other dynamic
streams must be prepared and
verified separately.

The accepted dynamic path does
not establish guaranteed support
for arbitrary format changes.

## 14. Performance Evaluation

The comparative performance
measurements use a non-rendering
output sink.

The purpose is to evaluate
decoding throughput and CPU
execution time without raw
video storage overhead.

### Hardware pipeline timing

```bash
/usr/bin/time -p \
    "$MVX" run -- \
    gst-launch-1.0 -q \
    filesrc location=sample.h264 \
    ! h264parse \
    ! video/x-h264,stream-format=byte-stream,alignment=au \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12 \
    ! fakesink sync=false
```

The external `time` command must
be available for this example.

### Software pipeline timing

```bash
/usr/bin/time -p \
    gst-launch-1.0 -q \
    filesrc location=sample.h264 \
    ! h264parse \
    ! avdec_h264 \
    ! videoconvert \
    ! video/x-raw,format=NV12 \
    ! fakesink sync=false
```

These examples provide simple
end-to-end command timing.

The hardware example includes
GROTAXE MVX CLI preparation.

It therefore does not exactly
reproduce the project's controlled
decoder benchmark methodology.

### Basic calculations

```text
Throughput FPS = decoded frames / elapsed seconds

CPU time = user time + system time

Speedup = hardware FPS / software FPS

CPU time reduction (%) =
    (1 - hardware CPU time / software CPU time) * 100
```

The actual number of decoded frames
must be verified.

Elapsed time alone cannot establish
a valid performance result.

The release performance highlights
include:

| Metric | Measured result |
|---|---:|
| Maximum decoding speedup | 4.05x |
| Maximum CPU time reduction | 90.18% |
| Mean CPU time reduction | 79.05% |
| Highest median throughput | 143.39 FPS |

These results refer to the
documented benchmark scenarios.

See [Benchmarks](BENCHMARKS.md)
and [Test Methodology](TEST_METHODOLOGY.md).

## 15. Runtime Isolation

The CLI configures GStreamer
plugin selection for the
executed process.

It uses a dedicated plugin
directory and private registry.

The configured environment
includes the relevant GStreamer
plugin and registry variables.

### Inspect the selected decoder

```bash
"$MVX" inspect
```

### Inspect the normal system environment

From a shell that is not already
configured for GROTAXE MVX:

```bash
gst-inspect-1.0 video4linux2
```

The standard system plugin
should remain independently
available.

The GROTAXE MVX decoder
registration does not imply
that the standard system
registry must expose the same
hardware decoder.

### Inspect process-local configuration

```bash
"$MVX" run -- \
    bash -c 'env | grep -E "^GST_(PLUGIN|REGISTRY)"'
```

The output identifies the
configured plugin and registry
environment.

The CLI does not export these
variables into the calling
parent shell.

The launched process and its
descendants can inherit the
configured environment.

Do not globally export the
GROTAXE MVX plugin path into
system-wide shell configuration.

Use the explicit runtime entry
point for controlled integration.

Runtime isolation is not a
security sandbox.

The hardware driver and video
processing unit remain shared
system resources.

## 16. Logging and Diagnostics

GROTAXE MVX uses the existing
GStreamer logging infrastructure.

The `GST_DEBUG` environment
variable can be used to request
additional diagnostic information.

### Moderate diagnostic logging

```bash
GST_DEBUG=2 \
    "$MVX" run -- \
    gst-launch-1.0 \
    filesrc location=sample.h264 \
    ! h264parse \
    ! v4l2h264dec output-io-mode=mmap capture-io-mode=mmap \
    ! video/x-raw,format=NV12 \
    ! fakesink sync=false
```

### Decoder-focused self-test logging

```bash
GST_DEBUG="2,v4l2videodec:5,v4l2bufferpool:4,v4l2:4" \
GST_DEBUG_NO_COLOR=1 \
    "$MVX" self-test sample.h264 reference.nv12
```

The diagnostic output can include
hardware session transitions,
queue handling and decoder
state information.

### Save a local report

```bash
umask 077

LOGDIR=$(mktemp -d)

GST_DEBUG="2,v4l2videodec:5,v4l2bufferpool:4,v4l2:4" \
GST_DEBUG_NO_COLOR=1 \
    "$MVX" self-test sample.h264 reference.nv12 \
    > "$LOGDIR/self-test.log" 2>&1
```

Detailed logging can increase
CPU usage and alter benchmark
performance.

Do not compare heavily traced
runs with normal performance
measurements.

Review logs before sharing them
publicly.

## 17. Application Integration

GROTAXE MVX can be used as a
component within a compatible
GStreamer application.

The application should be started
through the configured CLI.

For example:

```bash
"$MVX" run -- /path/to/gstreamer-application
```

The example represents the
integration mechanism.

It does not establish compatibility
with an arbitrary application.

An application must use a
compatible GStreamer runtime
and select the appropriate
hardware decoding path.

### Explicit pipeline integration

Applications constructing their
own GStreamer pipelines should
select the validated configuration:

```text
h264parse
    -> H.264 byte-stream access units
    -> v4l2h264dec
    -> NV12 output
```

The validated memory modes are:

```text
output-io-mode=mmap
capture-io-mode=mmap
```

Applications may require additional
media negotiation, conversion,
synchronization or rendering stages.

These stages must be evaluated
separately.

### Automatic decoder selection

The presence of the registered
decoder can make it available
to GStreamer autoplugging
mechanisms.

However, automatic selection
depends on application policy,
caps negotiation, element ranks
and other available decoders.

Explicit decoder selection is
recommended for initial acceptance.

### Integration boundaries

The release does not automatically
enable hardware decoding in:

- Standalone FFmpeg.
- Browser multimedia engines.
- Applications using another framework.
- Existing container workloads.
- Arbitrary video monitoring services.

Such integration requires additional
application-specific work.

See [Limitations](LIMITATIONS.md).

## 18. Operational Recommendations

For reliable initial operation:

- Use a validated platform configuration.
- Keep the original system plugin available.
- Verify the runtime before application use.
- Start with a short H.264 elementary stream.
- Use matching software-reference output.
- Explicitly select NV12 and MMAP.
- Avoid concurrent unvalidated decoder workloads.
- Inspect available CMA memory.
- Maintain appropriate hardware cooling.
- Allow applications to terminate normally.
- Review driver errors before repeated retries.
- Validate the intended workload independently.

The runtime should not be used
as a substitute for application
testing.

Performance and resource behavior
depend on the complete multimedia
pipeline and system environment.

---

## Related Documentation

- [Installation](INSTALLATION.md)
- [Architecture](ARCHITECTURE.md)
- [Hardware](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Benchmarks](BENCHMARKS.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Validation](VALIDATION.md)
- [Troubleshooting](TROUBLESHOOTING.md)
- [Limitations](LIMITATIONS.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
