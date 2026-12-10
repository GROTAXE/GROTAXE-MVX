# GROTAXE MVX — Troubleshooting Guide

**Runtime Diagnostics, Compatibility Failures and Controlled Recovery**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Troubleshooting principles](#1-troubleshooting-principles)
- [Initial diagnostic workflow](#2-initial-diagnostic-workflow)
- [Common failure matrix](#3-common-failure-matrix)
- [Distribution integrity failures](#4-distribution-integrity-failures)
- [Installation failures](#5-installation-failures)
- [Platform and dependency failures](#6-platform-and-dependency-failures)
- [Hardware device availability](#7-hardware-device-availability)
- [Device permission failures](#8-device-permission-failures)
- [Firmware and kernel failures](#9-firmware-and-kernel-failures)
- [Decoder registration failures](#10-decoder-registration-failures)
- [Incorrect plugin selection](#11-incorrect-plugin-selection)
- [Private registry problems](#12-private-registry-problems)
- [Memory and CMA failures](#13-memory-and-cma-failures)
- [Thermal precondition failures](#14-thermal-precondition-failures)
- [Media negotiation failures](#15-media-negotiation-failures)
- [Self-test failures](#16-self-test-failures)
- [Dynamic resolution failures](#17-dynamic-resolution-failures)
- [Hardware resource recovery](#18-hardware-resource-recovery)
- [Performance problems](#19-performance-problems)
- [System update compatibility](#20-system-update-compatibility)
- [Diagnostic report preparation](#21-diagnostic-report-preparation)
- [Responsible issue reporting](#22-responsible-issue-reporting)

---

## 1. Troubleshooting Principles

GROTAXE MVX is a targeted
userspace compatibility layer.

Its operation depends on several
independent system components:

- Native RISC-V execution environment.
- GStreamer runtime.
- Dynamic shared libraries.
- V4L2 device access.
- MVX kernel driver.
- Device firmware.
- Hardware memory availability.
- Compatible media configuration.
- Correct runtime plugin selection.

A failure must be investigated
at the corresponding architectural
layer.

Do not assume that every decoding
failure is caused by the native
compatibility plugin.

Likewise, successful hardware
device registration does not
prove that the multimedia
pipeline is configured correctly.

### Recovery policy

The recommended troubleshooting
approach is to:

1. Observe the failure.
2. Preserve diagnostic information.
3. Identify the affected layer.
4. Verify package and runtime integrity.
5. Apply the smallest appropriate correction.
6. Repeat a bounded functional test.

Avoid unrelated system changes.

Do not replace system libraries,
change global memory configuration
or modify device permissions
without identifying the actual
cause of the failure.

## 2. Initial Diagnostic Workflow

Set the installed CLI path.

For example:

```bash
MVX="$HOME/.grotaxe-mvx/bin/grotaxe-mvx"
```

Use the actual installation
prefix on the target system.

### Step 1: Product identity

```bash
"$MVX" --version
"$MVX" --build-info
```

### Step 2: Native plugin integrity

```bash
"$MVX" verify
```

### Step 3: Runtime compatibility

```bash
"$MVX" check
```

### Step 4: Detailed diagnostics

```bash
"$MVX" doctor
```

### Step 5: Decoder registration

```bash
"$MVX" inspect
```

### Step 6: Short functional test

```bash
"$MVX" self-test sample.h264 reference.nv12
```

The test files must be prepared
as described in [Usage](USAGE.md).

Stop at the first failed stage
and investigate its cause.

Do not repeatedly execute hardware
tests when the compatibility
preconditions are not satisfied.

## 3. Common Failure Matrix

| Symptom | Possible cause | Initial action |
|---|---|---|
| Archive checksum mismatch | Incomplete or modified download | Obtain and verify the archive again |
| Package integrity failure | Missing or modified file | Verify the extracted package |
| Installation refused | Unsafe prefix or existing installation | Inspect ownership and permissions |
| Command not found | CLI directory absent from PATH | Use the full command path |
| Unsupported platform | Incorrect operating system or architecture | Inspect uname output |
| Unsupported GStreamer version | Runtime version mismatch | Inspect GStreamer installation |
| Shared library not found | Missing dynamic dependency | Inspect native dependencies |
| Device not found | Driver or hardware unavailable | Inspect V4L2 devices |
| Permission denied | Insufficient device access | Inspect device ownership and user identity |
| Decoder factory missing | Device probing or plugin loading issue | Run check and inspect |
| Incorrect plugin filename | Runtime selection conflict | Verify process-local configuration |
| Registry error | Invalid cache location or permissions | Inspect private cache |
| Insufficient CMA | Memory pressure or allocation state | Inspect memory and active workloads |
| Thermal guard failure | Excessive temperature or unavailable sensors | Inspect cooling and sensors |
| Not negotiated | Incompatible media configuration | Verify caps and memory modes |
| Reference mismatch | Incorrect reference or decoded output | Recheck input and reference integrity |
| Self-test timeout | Long input or stalled decoding | Test a short known stream |
| Dynamic transition failure | Unsupported stream change or session error | Collect decoder diagnostics |
| MMU abort | Hardware or driver-level failure | Stop testing and inspect kernel messages |
| Low throughput | Incorrect decoder selection or workload overhead | Verify the pipeline and measurement conditions |

These are initial diagnostic
hypotheses.

The exact cause must be
confirmed using the relevant
runtime evidence.

## 4. Distribution Integrity Failures

### Archive checksum mismatch

Verify the downloaded release
files:

```bash
sha256sum -c SHA256SUMS
```

If both listed archives are
not present, verify the intended
archive against its published
digest.

Do not install an archive
that fails integrity verification.

A mismatch may indicate:

- Incomplete download.
- Incorrect release file.
- Accidental file modification.
- Corrupted local storage.
- Untrusted file replacement.

Obtain the archive again from
the trusted project distribution.

### Extracted package mismatch

From the extracted package:

```bash
sha256sum -c SHA256SUMS
```

If verification fails, extract
the verified archive into a
new directory.

Do not edit the manifest
to make an incorrect package
pass validation.

### Installed plugin mismatch

```bash
"$MVX" verify
```

A mismatch indicates that the
installed native artifact differs
from the expected reference.

Preserve the affected installation
for investigation if necessary.

Use a verified package to
restore the installation through
a controlled removal and
reinstallation procedure.

## 5. Installation Failures

The installation manager requires
a suitable user-owned prefix.

### Inspect the prefix

```bash
PREFIX="$HOME/.grotaxe-mvx"

stat -c '%A %a %U:%G %n' "$PREFIX"
```

When relevant directories exist:

```bash
for path in \
    "$PREFIX" \
    "$PREFIX/bin" \
    "$PREFIX/lib"
do
    if [ -e "$path" ] || [ -L "$path" ]; then
        ls -ld "$path"
    fi
done
```

Check for:

- Incorrect owner.
- Group-writable directories.
- World-writable directories.
- Symbolic links.
- Existing conflicting files.
- An existing installation.

### Default prefix refused

The default prefix can contain
unrelated user-installed software.

Do not automatically change
its ownership or permissions.

Create a new dedicated prefix
instead:

```bash
PREFIX=$(mktemp -d "$HOME/grotaxe-mvx-install.XXXXXX")

./install.sh --prefix "$PREFIX"
```

The command must be executed
from the verified binary
distribution.

### Duplicate installation refused

An existing installation is
not silently overwritten.

Determine whether the installed
package is valid.

If replacement is required,
use the documented uninstallation
and reinstallation procedure.

### Uninstallation refused

The uninstaller checks the
expected package structure.

Manual modifications or conflicting
command entries may cause removal
to be refused.

Inspect the affected files and
preserve user data.

Do not recursively delete an
entire shared installation prefix.

See [Installation](INSTALLATION.md).

## 6. Platform and Dependency Failures

### Architecture mismatch

```bash
uname -s
uname -m
uname -r
```

The reference runtime requires
native Linux riscv64.

The distributed binary uses
the LP64D ABI.

It cannot be loaded directly
into an ARM or x86 process.

### GStreamer version mismatch

```bash
gst-inspect-1.0 --version

command -v gst-inspect-1.0
command -v gst-launch-1.0
```

The validated GStreamer version
is 1.24.2.

Unexpected executable locations
may indicate an alternative
GStreamer installation.

Do not bypass the runtime
version check as a general
compatibility solution.

### Inspect dynamic dependencies

Set the actual installation
prefix:

```bash
PREFIX="$HOME/.grotaxe-mvx"

PLUGIN="$PREFIX/lib/grotaxe-mvx/lib/gstreamer-1.0/libgstvideo4linux2.so"
```

Inspect the verified native
artifact:

```bash
file "$PLUGIN"

readelf -h "$PLUGIN"

readelf -d "$PLUGIN"

ldd -r "$PLUGIN"
```

The diagnostic tools must
be installed on the target
system.

Look for missing libraries
or unresolved symbols.

The distributed artifact
does not contain embedded
RPATH or RUNPATH.

Its dependencies are resolved
through the target system's
dynamic library configuration.

Do not create arbitrary
shared-library symbolic links
to work around missing
dependencies.

Install the appropriate
distribution package or use
the validated software environment.

## 7. Hardware Device Availability

Inspect available V4L2 devices:

```bash
ls -l /dev/video*
```

Inspect the reference device:

```bash
cat /sys/class/video4linux/video0/name
```

If v4l2-ctl is available:

```bash
v4l2-ctl --device=/dev/video0 --all
```

The validated reference device
uses the `mvx` driver.

The device path alone does
not establish device identity.

Another video device may
appear at the same path
on a different system.

The v0.1.0 runtime checks
the reference device path.

Arbitrary device numbering
and multi-device selection
are not validated features.

If the expected hardware
device is unavailable, investigate
the platform kernel, driver
and firmware configuration.

Do not create a replacement
device node manually.

## 8. Device Permission Failures

The GROTAXE MVX runtime
is intended to execute
without root privileges.

Inspect the executing user:

```bash
id
```

Inspect the hardware device:

```bash
ls -l /dev/video0

test -r /dev/video0 &&
    echo "Read access available"

test -w /dev/video0 &&
    echo "Write access available"
```

When the getfacl utility
is available:

```bash
getfacl /dev/video0
```

Device access can be influenced
by:

- Device ownership.
- Group membership.
- Access control lists.
- Active local sessions.
- Device access policies.
- Service confinement.

The expected permissions are
part of the platform security
configuration.

On some systems, video-device
access may be granted through
a designated group.

Such access must be configured
by the system administrator
according to the actual
platform policy.

Do not make hardware devices
world-writable.

Do not grant unrestricted
access to all DMA heaps.

Do not run the entire
multimedia application as
root merely to bypass an
access failure.

### DMA memory interfaces

The validated environment
also exposes Linux DMA
memory infrastructure.

For diagnostic purposes:

```bash
ls -l /dev/dma_heap/ 2>/dev/null || true
```

The required permissions can
differ between buffer modes
and driver implementations.

The validated GROTAXE MVX path
uses MMAP.

A permission workaround for
an unrelated DMA-BUF workload
must not automatically be
applied to the GROTAXE MVX
runtime.

## 9. Firmware and Kernel Failures

Inspect the kernel version:

```bash
uname -r
```

The validated kernel is:

```text
6.6.63-ky
```

Inspect the reference firmware:

```bash
ls -l \
    /lib/firmware/linlon-v52_v76-80-2/h264dec.fwb
```

This path describes the
validated platform configuration.

Firmware layout can differ
on other systems.

When the user has permission
to read kernel logs:

```bash
journalctl -k -b --no-pager |
    grep -Ei 'linlon|mvx|firmware|cma'
```

Look for relevant driver
initialization and firmware
loading messages.

Not every kernel message
indicates a fatal error.

Interpret messages in the
context of the observed
failure.

The compatibility plugin
does not supply missing
hardware firmware.

Use the platform provider's
authorized firmware and
kernel distribution.

Do not install unknown
firmware from untrusted
sources.

## 10. Decoder Registration Failures

The expected GStreamer factory
is:

```text
v4l2h264dec
```

Run:

```bash
"$MVX" check

"$MVX" inspect
```

Possible causes of registration
failure include:

- Missing hardware device.
- Incorrect driver identity.
- Insufficient device access.
- Native plugin loading failure.
- Unsupported GStreamer version.
- Incompatible device capability behavior.
- Registry initialization failure.

The standard system GStreamer
plugin may not expose the
hardware decoder on the
reference platform.

This is not independently
evidence of a GROTAXE MVX
failure.

The relevant test is decoder
registration through the
configured compatibility
environment.

## 11. Incorrect Plugin Selection

Inspect the selected decoder:

```bash
"$MVX" inspect |
    grep -E 'Filename|Rank'
```

The selected filename should
identify the GROTAXE MVX
installation.

The original system plugin
normally resides in the
distribution's GStreamer
plugin directory.

For example:

```text
/usr/lib/riscv64-linux-gnu/gstreamer-1.0/
```

The compatibility plugin is
stored separately.

Inspect the configured
process environment:

```bash
"$MVX" run -- \
    bash -c 'env | grep -E "^GST_(PLUGIN|REGISTRY)"'
```

If plugin selection fails,
do not copy the compatibility
plugin over the original
system library.

Do not remove the standard
system V4L2 plugin.

Verify the runtime installation,
environment and private
registry instead.

## 12. Private Registry Problems

GROTAXE MVX uses a private
GStreamer registry.

The cache location normally
follows:

```text
${XDG_CACHE_HOME:-$HOME/.cache}/grotaxe-mvx
```

The runtime checks the
appropriate ownership and
permissions of its private
cache directory.

Inspect the location reported
by the compatibility check:

```bash
"$MVX" check
```

Possible cache-related failures
include:

- Invalid cache path.
- Incorrect directory owner.
- Unsafe directory permissions.
- Symbolic-link conflicts.
- Stale or damaged registry data.
- Incompatible environment configuration.

### Isolated registry diagnostic

A new private cache can be
used to distinguish existing
registry problems from
runtime compatibility failures.

```bash
DIAG_CACHE=$(mktemp -d)

XDG_CACHE_HOME="$DIAG_CACHE" "$MVX" check

XDG_CACHE_HOME="$DIAG_CACHE" "$MVX" inspect
```

If the new cache succeeds,
investigate the original
GROTAXE MVX cache separately.

Do not delete the entire
user GStreamer cache.

Do not remove unrelated
application cache data.

The temporary diagnostic
directory may be removed
after testing, once it is
no longer needed.

Review its contents before
removal.

## 13. Memory and CMA Failures

The hardware decoder depends
on available device memory
and the kernel memory
allocation infrastructure.

Inspect memory:

```bash
grep -E '^(MemTotal|MemAvailable|Cached|CmaTotal|CmaFree):' \
    /proc/meminfo
```

The reference environment
contains 384 MiB of
configured CMA memory.

The self-test requires
160 MiB of available CMA
as a test safeguard.

A lower available-CMA value
can cause the self-test
to be refused.

### Common causes

- Active multimedia workloads.
- Other hardware accelerator use.
- General system memory activity.
- File caching.
- Contiguous allocation limitations.
- Driver resource retention.

A reduction in `CmaFree`
does not independently
demonstrate a memory leak.

CMA-backed memory can also
be affected by normal
movable-memory activity.

### Inspect competing workloads

If the fuser utility is
available:

```bash
fuser -v /dev/video0
```

The visibility of processes
can depend on user permissions.

An empty result from an
unprivileged inspection is
not conclusive evidence
that the device is idle.

Stop only known applications
under the operator's control.

### Recovery recommendations

- Allow existing decoder operations to finish.
- Close unnecessary multimedia applications.
- Allow temporary memory pressure to subside.
- Repeat the memory inspection.
- Retry a short functional test when appropriate.

Do not globally drop kernel
caches as a routine
GROTAXE MVX recovery method.

Do not change CMA boot
parameters without separate
platform-level investigation.

Privileged CMA bitmap and
DMA-BUF inspection can be
useful for advanced engineering
diagnostics.

Such inspection is not
required for ordinary
product installation.

See [Stability](STABILITY.md).

## 14. Thermal Precondition Failures

The self-test checks readable
thermal sensors before
executing its bounded
decoding workload.

Inspect the available sensors:

```bash
for zone in /sys/class/thermal/thermal_zone*; do
    if [ -r "$zone/type" ] &&
       [ -r "$zone/temp" ]; then
        printf '%s: ' "$(cat "$zone/type")"
        cat "$zone/temp"
    fi
done
```

Linux thermal sensor values
commonly use millidegrees
Celsius.

The configured self-test
thermal guard is 85 degrees
Celsius.

Failure can occur when the
required sensor conditions
are not satisfied.

The threshold is a software
validation safeguard, not
a certified hardware thermal
limit.

If thermal conditions are
unsuitable:

- Stop the test workload.
- Inspect hardware cooling.
- Allow the board to cool.
- Verify sensor availability.
- Retry only when conditions are appropriate.

Do not bypass the thermal
guard or disable platform
thermal protection.

## 15. Media Negotiation Failures

The validated decoder input
configuration is:

```text
video/x-h264,stream-format=byte-stream,alignment=au
```

The validated decoded output
configuration is:

```text
video/x-raw,format=NV12
```

The validated queue modes are:

```text
output-io-mode=mmap
capture-io-mode=mmap
```

A negotiation failure can
occur when one or more
pipeline elements do not
accept the requested media
configuration.

### Check the parser

```bash
gst-inspect-1.0 h264parse
```

### Check the hardware decoder

```bash
"$MVX" inspect
```

### Test a minimal pipeline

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

Remove unvalidated downstream
rendering or conversion
requirements when establishing
the basic decoding path.

Do not force a fixed output
resolution when testing
dynamic-resolution streams.

Do not assume that the
hardware decoder accepts
every advertised profile,
memory mode or pixel format.

## 16. Self-Test Failures

The self-test compares decoded
output against the supplied
NV12 reference file.

A failure may originate
from:

- Incorrect input stream.
- Incorrect reference file.
- Wrong decoded pixel format.
- Incorrect frame dimensions.
- Different frame sequence.
- Truncated reference.
- Decoder output mismatch.
- Runtime precondition failure.
- Hardware processing failure.
- Test timeout.

### Inspect the input files

```bash
ls -lh sample.h264 reference.nv12

sha256sum sample.h264 reference.nv12
```

For the documented 60-frame
640x384 synthetic workload,
the expected packed NV12
reference size is:

```text
22,118,400 bytes
```

Verify:

```bash
stat -c '%s bytes' reference.nv12
```

Regenerate the software
reference from the exact
same encoded input when
its origin is uncertain.

### Separate decoding from comparison

The hardware pipeline can
also be tested using a
non-rendering sink.

If that pipeline succeeds
but the self-test reports
a byte mismatch, investigate
the decoded output layout
and reference correctness.

Do not treat successful
pipeline completion as proof
of correct output.

### Timeout

The self-test is intentionally
bounded.

A long input can exceed
the 30-second pipeline
timeout.

Use a short representative
stream rather than disabling
the test safeguards.

If a short known stream
also times out, inspect
decoder and kernel logs.

## 17. Dynamic Resolution Failures

The validated dynamic
transition sequence is:

```text
1280x720 -> 1920x1080 -> 1280x720
```

Dynamic reconfiguration
requires coordinated
decoder draining, buffer
pool teardown and hardware
session reopening.

A transition can fail
when the required decoder
state is not established.

Relevant failure categories
include:

- Unexpected drain completion.
- Pending frames not drained.
- Invalid device descriptor state.
- Buffer pool lifecycle failure.
- Hardware session reopening failure.
- CAPTURE queue reconfiguration failure.
- Driver or firmware errors.

Collect focused diagnostics:

```bash
GST_DEBUG="2,v4l2videodec:5,v4l2bufferpool:4,v4l2:4" \
GST_DEBUG_NO_COLOR=1 \
    "$MVX" self-test \
    dynamic.h264 \
    dynamic-reference.nv12
```

The accepted dynamic test
requires correct decoded
output and controlled session
transitions.

If the transition fails,
allow the application to
terminate normally.

Do not automatically repeat
a failed hardware transition
inside the same application
session.

The compatibility implementation
uses failure-state handling
to prevent unsafe continuation
after unexpected transition
results.

Collect the relevant logs
and investigate before
starting another test.

## 18. Hardware Resource Recovery

After normal application
termination, the decoder
should release its active
hardware resources.

The accepted validation
workloads demonstrate
recovery of the observed
CMA allocation state and
DMA-BUF inventory.

### Inspect memory after execution

```bash
grep -E '^(MemAvailable|CmaTotal|CmaFree):' \
    /proc/meminfo
```

### Inspect device users

```bash
fuser -v /dev/video0
```

Additional privileged
inspection may be required
for complete process
visibility.

### Investigate relevant kernel errors

```bash
journalctl -k -b --no-pager |
    grep -Ei \
    'MMU ABORT|Firmware rsp: Error|Failed to stream on|stream off error|call trace|kernel panic|out of memory'
```

This command can include
messages from earlier
unrelated operations.

Correlate the timestamps
with the observed failure.

### Hardware-level error handling

If a hardware MMU abort,
persistent firmware error
or kernel-level fault occurs:

1. Stop the affected test.
2. Preserve the relevant diagnostic logs.
3. Inspect remaining device users.
4. Avoid repeated uncontrolled decoder retries.
5. Evaluate whether the hardware remains available.
6. Use the platform's controlled recovery procedure if required.

Do not automatically unload
kernel modules or reset
shared hardware while other
applications may be using it.

A reboot may be appropriate
if a driver fault cannot be
resolved through normal
application teardown.

It must be performed as
a separate operator decision
after considering active
system workloads.

## 19. Performance Problems

A lower-than-expected
performance result does
not necessarily indicate
a compatibility defect.

### Verify hardware decoder selection

```bash
"$MVX" inspect
```

Use explicit decoder
selection:

```text
v4l2h264dec
```

Do not assume that automatic
decoder selection chooses
the hardware path.

### Compare equivalent pipelines

Use:

- The same encoded input.
- The same output format.
- Equivalent sink conditions.
- Comparable system activity.
- Comparable thermal conditions.
- Verified decoded frame counts.

### Avoid raw-output storage overhead

For decoding throughput
measurements, use:

```text
fakesink sync=false
```

Writing decoded NV12 frames
to storage can substantially
influence elapsed time.

A renderer or synchronized
sink can introduce different
timing constraints.

### CPU time interpretation

The release reports up to
90.18 percent reduction
in accumulated CPU time.

This does not mean that
instantaneous CPU utilization
must fall by the same
percentage.

Pipeline preparation, parsing
and buffer management still
consume CPU resources.

### Reference performance environment

The documented performance
measurements use:

- Orange Pi RV2.
- Ky X1.
- Eight CPU cores at 1.6 GHz.
- Passive copper heatsinks.
- GStreamer 1.24.2.
- Non-rendering output.
- No raw video output to disk.

The maximum observed
speedup is 4.05x.

Results obtained under
different conditions may
differ substantially.

See [Benchmarks](BENCHMARKS.md)
and [Test Methodology](TEST_METHODOLOGY.md).

## 20. System Update Compatibility

System package updates can
change:

- GStreamer libraries.
- GLIBC.
- Device discovery components.
- Kernel behavior.
- Driver dependencies.
- Firmware availability.

The validation campaign
includes successful operation
after a system maintenance
update and reboot.

This does not guarantee
compatibility with every
future update.

After a relevant system
update, repeat:

```bash
"$MVX" verify
"$MVX" check
"$MVX" doctor
```

Then perform a short
functional self-test:

```bash
"$MVX" self-test sample.h264 reference.nv12
```

If the native plugin
checksum remains valid
but runtime operation fails,
investigate the updated
software environment.

Do not automatically
downgrade security updates
or replace system libraries.

The compatibility change
must be identified before
choosing a recovery strategy.

## 21. Diagnostic Report Preparation

A useful diagnostic report
should describe the affected
configuration and the first
observed failure.

Create a private temporary
report directory:

```bash
umask 077

REPORT=$(mktemp -d)

printf 'Report directory: %s\n' "$REPORT"
```

Collect command output
without modifying the
runtime:

```bash
capture() {
    local name="$1"
    shift

    local rc=0

    "$@" > "$REPORT/$name.txt" 2>&1 || rc=$?

    printf '%s\t%s\n' "$name" "$rc" \
        >> "$REPORT/exit-status.tsv"
}

capture version "$MVX" --version
capture build-info "$MVX" --build-info
capture verify "$MVX" verify
capture check "$MVX" check
capture doctor "$MVX" doctor
capture inspect "$MVX" inspect

capture kernel uname -r
capture architecture uname -m
capture gstreamer gst-inspect-1.0 --version

capture memory grep \
    -E '^(MemAvailable|CmaTotal|CmaFree):' \
    /proc/meminfo
```

These files are local
diagnostic materials.

The report directory is
not intended to be published
automatically.

Inspect the results before
sharing them.

When appropriate, collect
a separate short functional
test log.

Avoid including unrelated
system journals or application
configuration.

## 22. Responsible Issue Reporting

When reporting a problem,
provide the following
information where available:

```text
GROTAXE MVX version:
Hardware platform:
SoC:
Memory configuration:
Operating system:
Kernel version:
GStreamer version:
V4L2 driver:
Device path:
Native plugin verification:
Runtime compatibility result:
Input codec and profile:
Input resolution:
Input frame rate:
Pipeline configuration:
Observed failure:
Expected behavior:
Reproduction steps:
Relevant sanitized logs:
```

Include a short reproducible
test case whenever possible.

Synthetic test media is
preferable to private
user recordings.

Review all submitted
diagnostics for sensitive
information.

Do not publish:

- Authentication tokens.
- Passwords.
- Private keys.
- Private network addresses.
- Personal usernames.
- Unrelated system configuration.
- Private media.
- Sensitive local filesystem paths.
- Confidential application data.

Security vulnerabilities
should be handled according
to [Security](../SECURITY.md).

Public issue reports should
focus on the smallest
reproducible compatibility
problem.

---

## Related Documentation

- [Installation](INSTALLATION.md)
- [Usage](USAGE.md)
- [Architecture](ARCHITECTURE.md)
- [Hardware](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Validation](VALIDATION.md)
- [Stability](STABILITY.md)
- [Limitations](LIMITATIONS.md)
- [Security](../SECURITY.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
