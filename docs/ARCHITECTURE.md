# GROTAXE MVX — System Architecture

**Native RISC-V Hardware Decoder Compatibility Engineering**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Architectural overview](#1-architectural-overview)
- [System layers](#2-system-layers)
- [Native implementation](#3-native-implementation)
- [Decoder registration](#4-decoder-registration)
- [Video data path](#5-video-data-path)
- [CAPTURE queue initialization](#6-capture-queue-initialization)
- [Empty buffer handling](#7-empty-buffer-handling)
- [Format epoch management](#8-format-epoch-management)
- [Hardware session lifecycle](#9-hardware-session-lifecycle)
- [Drain flow and state integrity](#10-drain-flow-and-state-integrity)
- [Memory and resource management](#11-memory-and-resource-management)
- [Runtime isolation](#12-runtime-isolation)
- [Command-line interface](#13-command-line-interface)
- [Installation architecture](#14-installation-architecture)
- [Build architecture](#15-build-architecture)
- [Integrity model](#16-integrity-model)
- [Failure containment](#17-failure-containment)
- [Source organization](#18-source-organization)
- [Design boundaries](#19-design-boundaries)
- [Related documentation](#20-related-documentation)

---

## 1. Architectural Overview

GROTAXE MVX is a userspace compatibility layer built on
the GStreamer Video4Linux2 plugin architecture.

Its purpose is to establish a functional and reliable
decoding interface between GStreamer applications and
the validated Linlon MVX hardware video decoder.

The implementation preserves the existing Linux kernel
driver and hardware firmware.

Hardware-specific compatibility behavior is implemented
within the native GStreamer plugin.

The runtime distribution also provides a command-line
interface and a user-space installation system.

### High-level architecture

```mermaid
flowchart TD
    APP["Multimedia application"]
    CLI["GROTAXE MVX CLI"]
    GST["GStreamer pipeline"]
    MVX["GROTAXE MVX V4L2 plugin"]
    API["Linux V4L2 API"]
    DRIVER["Linlon MVX kernel driver"]
    FW["Device firmware"]
    VPU["Hardware video processing unit"]
    RAW["Decoded NV12 frames"]

    APP --> CLI
    CLI --> GST
    GST --> MVX
    MVX --> API
    API --> DRIVER
    DRIVER --> FW
    FW --> VPU
    VPU --> RAW
    RAW --> GST
```

The CLI establishes the runtime environment before
executing the requested application or command.

It is not a separate video processing stage.

The native compatibility plugin participates directly
in the GStreamer multimedia pipeline.

## 2. System Layers

The architecture can be divided into five principal layers.

| Layer | Responsibility |
|---|---|
| Application | Multimedia processing and pipeline configuration |
| Runtime management | Environment preparation, integrity and decoder verification |
| Multimedia compatibility | GStreamer V4L2 decoder registration and hardware session management |
| Kernel interface | V4L2 device operations and hardware resource management |
| Hardware | Firmware-assisted video decoding |

GROTAXE MVX operates primarily within the runtime
management and multimedia compatibility layers.

The kernel and hardware layers are supplied by the
target platform.

This design avoids requiring a replacement kernel
or new device firmware.

## 3. Native Implementation

The native compatibility component is distributed as:

    libgstvideo4linux2.so

The plugin is based on the Ubuntu source package:

    gst-plugins-good1.0
    1.24.2-1ubuntu1.10

The distributed native component has the following
characteristics:

| Property | Value |
|---|---|
| Object format | ELF64 |
| Byte order | Little-endian |
| Architecture | RISC-V |
| ABI | LP64D |
| Object type | Dynamically linked shared object |
| GStreamer version | 1.24.2 |
| Plugin name | video4linux2 |
| Decoder element | v4l2h264dec |
| Decoder rank | Primary + 1 (257) |
| Binary size | 384,920 bytes |

The functional implementation modifies four files in
the GStreamer V4L2 subsystem:

- `sys/v4l2/gstv4l2.c`
- `sys/v4l2/gstv4l2bufferpool.c`
- `sys/v4l2/gstv4l2videodec.c`
- `sys/v4l2/gstv4l2videodec.h`

The original GStreamer architecture remains the
foundation of the compatibility layer.

Device-specific compatibility behavior is restricted
to the relevant decoder paths and conditions.

The project does not implement a separate H.264
decoding algorithm in userspace.

## 4. Decoder Registration

GStreamer uses device probing and capability negotiation
to determine which V4L2 devices can be exposed as
multimedia elements.

A hardware decoder is generally expected to accept
compressed video data and produce uncompressed video
frames.

The Linlon MVX interface on the validated platform
exposes mixed compressed and uncompressed format
capabilities during enumeration.

This can prevent the standard GStreamer decoder
classification logic from recognizing the device as
a suitable H.264 decoder.

GROTAXE MVX introduces device-specific capability
handling for the MVX driver.

The compatibility implementation narrows the effective
decoder capabilities used for registration to the
supported H.264 input and NV12 output path.

### Registration characteristics

| Property | Validated value |
|---|---|
| Driver identifier | mvx |
| Reference device | /dev/video0 |
| Decoder factory | v4l2h264dec |
| Input media type | video/x-h264 |
| Stream format | byte-stream |
| Alignment | au |
| Output media type | video/x-raw |
| Output pixel format | NV12 |

The compatibility behavior enables the hardware decoder
factory to be registered without changing the kernel
device interface.

Advertised capabilities are not equivalent to exhaustive
hardware validation. Only the tested configurations are
listed as validated release capabilities.

## 5. Video Data Path

The validated hardware decoding path uses a V4L2
memory-to-memory interface.

Compressed H.264 access units are delivered to the
OUTPUT queue.

Decoded NV12 frames are retrieved from the CAPTURE
queue.

```mermaid
flowchart LR
    INPUT["H.264 stream"]
    PARSER["h264parse"]
    DEC["v4l2h264dec"]
    OUTPUT["V4L2 OUTPUT queue"]
    HW["Linlon MVX hardware"]
    CAPTURE["V4L2 CAPTURE queue"]
    NV12["NV12 frames"]
    SINK["Downstream element"]

    INPUT --> PARSER --> DEC
    DEC --> OUTPUT --> HW
    HW --> CAPTURE --> NV12 --> SINK
```

Both queues use MMAP in the validated configuration.

The V4L2 OUTPUT queue name describes data sent to
the device, while the CAPTURE queue contains data
produced by the device.

### Reference pipeline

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

This example assumes that the GROTAXE MVX command
is available in the user's PATH.

The example performs decoding without rendering
or storing the raw output.

See [Usage](USAGE.md) for additional examples.

## 6. CAPTURE Queue Initialization

Hardware video decoders may require an initial
source-change negotiation before the final output
resolution and buffer layout become available.

The validated MVX device requires the decoding
queues to be initialized before its initial
source-change behavior can be handled correctly.

GROTAXE MVX manages this initialization phase using
explicit decoder state.

The compatibility behavior permits the initial
hardware decoding process to begin and handles
the required CAPTURE queue reconfiguration.

The implementation distinguishes between initial
format establishment and subsequent decoding
operation.

An internal initialization state tracks whether the
initial decoding phase has been completed.

This mechanism prevents the initial CAPTURE
configuration from being treated as an ordinary
steady-state decoding configuration.

The objective is to establish the correct decoded
frame format and buffer layout before normal frame
delivery.

## 7. Empty Buffer Handling

A V4L2 CAPTURE queue can return buffers that do not
contain a valid decoded video frame.

On the validated MVX interface, empty CAPTURE buffers
can occur during the initial decoding sequence.

If such a buffer is treated as a valid video frame,
the multimedia framework may deliver incorrect
output or lose synchronization with decoder frame
accounting.

GROTAXE MVX introduces targeted handling for these
empty CAPTURE buffers.

The compatibility behavior applies under specific
conditions, including:

- The MVX device path.
- A decoder-owned CAPTURE buffer pool.
- Multi-planar CAPTURE operation.
- MMAP memory mode.
- NV12 output.
- Empty payloads in the expected planes.
- Absence of frame-present, terminal or error flags.
- Appropriate buffer ownership and queue state.

Buffers identified as empty initialization or
control returns are recycled rather than delivered
as decoded video frames.

The recycling path resets the relevant allocator
state and returns the buffer to the hardware queue.

A bounded retry mechanism prevents indefinite
processing of consecutive empty buffers.

The implementation contains a guard for excessive
empty CAPTURE returns, with a threshold of 64.

Unexpected buffer errors are not silently converted
into successful frame output.

This behavior is necessary to preserve correct
frame accounting and decoded output integrity.

## 8. Format Epoch Management

A format epoch represents a decoding configuration
associated with a particular negotiated stream format.

When a new OUTPUT configuration is established,
the CAPTURE initialization state must reflect the
new decoding context.

Reusing stale initialization state across format
changes can cause incorrect buffer configuration
and hardware session behavior.

GROTAXE MVX resets the initial decoding phase state
when an appropriate new MVX H.264 format epoch
is established.

This mechanism coordinates initial CAPTURE negotiation
with subsequent format changes.

### Conceptual format epoch model

```mermaid
flowchart TD
    A["New OUTPUT configuration"]
    B["Reset initialization state"]
    C["Initial CAPTURE negotiation"]
    D["Valid decoded output"]
    E["Steady-state decoding"]
    F{"Format change required?"}
    G["Drain and transition"]

    A --> B --> C --> D --> E --> F
    F -->|No| E
    F -->|Yes| G --> A
```

This diagram represents the architectural logic,
rather than an exact representation of every
GStreamer callback.

The format epoch mechanism does not replace
hardware session lifecycle management.

Both mechanisms operate together during validated
dynamic resolution changes.

## 9. Hardware Session Lifecycle

Dynamic format changes require careful coordination
of the decoder queues, buffer pools and hardware
session.

The GROTAXE MVX implementation manages the hardware
session transition using controlled teardown
and reinitialization.

The validated dynamic resolution transition path
performs the following conceptual sequence:

1. Identify a required decoder format change.
2. Drain the active decoding session.
3. Stop the relevant decoding queues and buffer pools.
4. Verify that decoder tasks and device references
   are in the expected state.
5. Close the existing device session.
6. Verify that the previous device descriptors
   have been released.
7. Reopen the hardware device.
8. Restore the expected decoder configuration.
9. Reset the format initialization state.
10. Continue decoding using the new configuration.

### Session transition architecture

```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open
    Open --> Configured
    Configured --> Decoding
    Decoding --> Draining: Format change
    Draining --> Stopped: Drain accepted
    Stopped --> Closed: Descriptor verification
    Closed --> Open: Reopen session
    Draining --> Failed: Unexpected drain result
    Stopped --> Failed: Invalid resource state
    Failed --> Closed: Normal teardown
```

The implementation verifies the device lifecycle
using process-local file descriptor inspection.

Device descriptors referring to the same character
device are identified through their device identity.

The validated close operation requires the expected
two device descriptors before closure and zero
remaining matching descriptors after closure.

The hardware session is reopened only after the
required conditions have been satisfied.

This prevents the implementation from treating an
incomplete device teardown as a successful
session transition.

The validation campaign confirms 166 successful
dynamic session transitions across the accepted
test sessions.

The tested resolution transition sequence is:

    1280x720 -> 1920x1080 -> 1280x720

Support for arbitrary stream transitions outside
the tested configurations is not claimed.

## 10. Drain Flow and State Integrity

Correct decoder draining is required to complete
the active decoding session without discarding
pending video frames.

GStreamer and the V4L2 decoder implementation use
flow return values to describe the outcome of
stream processing operations.

The GROTAXE MVX transition implementation recognizes
both normal successful completion and the expected
V4L2 last-buffer completion flow.

The accepted completion conditions include:

- `GST_FLOW_OK`
- `GST_V4L2_FLOW_LAST_BUFFER`

Unexpected drain results prevent the hardware session
from being treated as successfully completed.

The implementation also preserves the existing input
state until the required session transition has
completed successfully.

A session failure state prevents unsafe automatic
repetition of a failed format transition.

Pending frames that cannot be drained correctly
are treated as an error condition.

These mechanisms maintain consistency between:

- GStreamer input state.
- Pending decoder frame accounting.
- V4L2 OUTPUT and CAPTURE queues.
- Decoder task state.
- Hardware device lifecycle.
- Negotiated output format.

The objective is reliable stream continuation
without silently accepting frame loss or invalid
hardware state.

## 11. Memory and Resource Management

Hardware video decoding requires coordinated memory
management between userspace, the kernel driver and
the video processing unit.

The validated platform uses Linux Contiguous Memory
Allocator infrastructure.

### Memory architecture

```mermaid
flowchart TD
    GST["GStreamer decoder"]
    POOL["V4L2 buffer pool"]
    MAP["MMAP buffers"]
    DRIVER["MVX kernel driver"]
    CMA["Contiguous Memory Allocator"]
    HW["Hardware decoder"]

    GST --> POOL --> MAP
    MAP --> DRIVER
    DRIVER --> CMA
    DRIVER --> HW
    CMA --> HW
```

The diagram is a logical representation of the
validated memory-management relationship.

The kernel and hardware driver remain responsible
for the actual device memory allocation behavior.

GROTAXE MVX manages the userspace buffer lifecycle
through the existing GStreamer V4L2 infrastructure.

### Resource validation

The validation process examines:

- CMA area allocation state.
- CMA bitmap integrity.
- DMA-BUF objects.
- Process resident memory.
- Process file descriptors.
- Hardware device availability after decoding.
- Relevant kernel error messages.

Accepted tests demonstrate restoration of the
recorded CMA allocation state after decoding.

The recorded DMA-BUF inventory returns to the
observed baseline after the accepted tests.

CMA free-memory values can vary due to general
Linux memory activity and file caching.

For this reason, resource validation does not rely
exclusively on the `CmaFree` value reported by
`/proc/meminfo`.

The product does not change CMA configuration,
kernel memory settings or global memory policies.

The validated MMAP path is not represented as a
verified zero-copy implementation.

## 12. Runtime Isolation

GROTAXE MVX uses process-local plugin selection.

The modified native plugin is installed separately
from the operating system's original GStreamer plugin.

The command-line interface prepares the plugin
search environment and selects a private
GStreamer registry.

Relevant GStreamer environment variables include:

- `GST_PLUGIN_PATH`
- `GST_PLUGIN_PATH_1_0`
- `GST_PLUGIN_SYSTEM_PATH`
- `GST_PLUGIN_SYSTEM_PATH_1_0`
- `GST_REGISTRY`
- `GST_REGISTRY_1_0`

The runtime environment is explicitly configured
for the application launched through the CLI.

The product checks that the registered decoder
resolves to the expected installed compatibility
plugin.

### Runtime separation

```mermaid
flowchart TD
    NORMAL["Regular application"]
    WRAPPED["Application launched through GROTAXE MVX"]
    STOCKREG["Standard GStreamer registry"]
    PRIVREG["Private MVX registry"]
    STOCK["Original system V4L2 plugin"]
    LOCAL["Installed MVX compatibility plugin"]
    API["Shared Linux V4L2 infrastructure"]

    NORMAL --> STOCKREG --> STOCK --> API
    WRAPPED --> PRIVREG --> LOCAL --> API
```

The original system plugin remains available to
applications outside the GROTAXE MVX environment.

Other required GStreamer components can continue
to be loaded from the system plugin directory.

Within the configured process, the compatibility
library replaces selection of the original V4L2
plugin library. It is not loaded as an unrelated
second implementation of the same plugin.

This is an environment and plugin-selection
isolation mechanism.

It is not an operating-system sandbox or a
security boundary.

Processes still share the kernel driver, hardware
decoder and available system resources.

## 13. Command-Line Interface

The GROTAXE MVX CLI provides a controlled interface
for runtime verification, diagnostics and
application execution.

### Supported commands

| Command | Responsibility |
|---|---|
| `--help` | Command information |
| `--version` | Product version |
| `--build-info` | Native component information |
| `verify` | Plugin checksum verification |
| `check` | Runtime compatibility validation |
| `doctor` | Detailed system and runtime diagnostics |
| `inspect` | GStreamer hardware decoder inspection |
| `run` | Execute a command with the configured environment |
| `self-test` | Compare hardware-decoded output against a reference |

The CLI performs checks related to:

- Operating system and CPU architecture.
- Supported GStreamer version.
- Installed native plugin integrity.
- Hardware device access.
- Runtime plugin registration.
- Correct plugin selection.

The `doctor` command reports additional information
about system libraries, memory and thermal sensors.

The `run` command executes the requested application
within the configured GROTAXE MVX environment.

Application exit status is preserved.

The `self-test` command performs hardware decoding
and compares the generated NV12 byte stream against
the supplied reference data.

A successful compatibility check does not alone
establish that every possible input stream can
be decoded correctly.

Functional decoding validation requires an
appropriate test workload.

## 14. Installation Architecture

GROTAXE MVX uses a user-space installation model.

The installer verifies the package inventory,
integrity manifest and platform requirements
before installing the product.

A typical installation layout is:

```text
<PREFIX>/
├── bin/
│   └── grotaxe-mvx
└── lib/
    └── grotaxe-mvx/
        ├── VERSION
        ├── LICENSE
        ├── LICENSE-MIT
        ├── LICENSING.md
        ├── AUTHORS
        ├── COPYRIGHT
        ├── SHA256SUMS
        ├── install.sh
        ├── uninstall.sh
        ├── bin/
        │   └── grotaxe-mvx
        ├── lib/
        │   └── gstreamer-1.0/
        │       └── libgstvideo4linux2.so
        └── scripts/
            └── manage-install.py
```

The executable entry in the prefix's `bin`
directory points to the installed CLI.

The installation manager is implemented using
the Python standard library.

The installer supports a custom user-owned prefix.

Installation does not require root privileges.

The installation manager checks directory ownership
and permissions, refuses conflicting installation
destinations and verifies the expected package
contents.

The uninstaller removes the verified installed
package and associated command entry without
removing unrelated user files.

User registry cache files are retained during
uninstallation.

The product does not automatically modify shell
startup files or system-wide environment
configuration.

## 15. Build Architecture

The native plugin is built from the corresponding
Ubuntu GStreamer source tree.

The complete source distribution contains the
original source base and an ordered patch series.

### Build process

```mermaid
flowchart TD
    SRC["Exact Ubuntu GStreamer source"]
    PATCH["Ordered compatibility patches"]
    NOTICE["Modification notices"]
    CONFIG["Meson configuration"]
    COMPILE["Native RISC-V compilation"]
    LINK["Portable linking"]
    VERIFY["ELF and dependency verification"]
    HASH["SHA-256 comparison"]
    ARTIFACT["Native GStreamer plugin"]

    SRC --> PATCH --> NOTICE --> CONFIG
    CONFIG --> COMPILE --> LINK --> VERIFY
    VERIFY --> HASH --> ARTIFACT
```

The native build system uses GCC, GNU binutils,
Meson, Ninja and the required development
dependencies.

The build configuration targets the required
GStreamer V4L2 plugin.

The resulting artifact is verified for:

- RISC-V ELF architecture.
- Expected ABI.
- Dynamic dependency resolution.
- Absence of embedded RPATH and RUNPATH.
- SHA-256 identity with the distributed plugin.

Bit-exact reproducibility has been established
through repeated native compilation in the
validated build environment.

Different compilers or development dependencies
may produce a different binary.

The reproducibility claim is limited to the
native plugin in the validated build environment,
rather than arbitrary systems or independently
recreated archive metadata.

## 16. Integrity Model

GROTAXE MVX uses SHA-256 checksums at multiple
levels.

| Integrity level | Purpose |
|---|---|
| Release archive | Distribution file verification |
| Package manifest | Verification of packaged components |
| Native plugin | Verification of the expected ELF artifact |
| Installer inventory | Validation of required files and package structure |
| Build manifest | Comparison against the reference native artifact |
| Functional reference | Byte-for-byte decoded output comparison |

### Native plugin checksum

```text
417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40
```

### ELF Build ID

```text
dc3ee1528fea9097e2034ea586ec9d74d4949618
```

The SHA-256 checksum identifies the distributed
native plugin.

Checksum verification establishes whether content
matches the expected digest.

A checksum is not a digital signature and does
not independently authenticate the publisher.

Users must obtain release files and checksums from
a trusted distribution location.

## 17. Failure Containment

GROTAXE MVX uses explicit validation and controlled
failure behavior.

The implementation does not silently treat
unsupported hardware state or invalid decoder
output as successful operation.

Examples of conditions requiring controlled failure
include:

- Unsupported platform or software configuration.
- Native plugin checksum mismatch.
- Missing hardware device permissions.
- Incorrect plugin selection.
- Excessive empty CAPTURE buffer returns.
- Unexpected decoder drain results.
- Invalid hardware session lifecycle state.
- Package installation conflicts.
- Modified package contents.

The runtime does not automatically modify the
kernel, device access permissions or system
libraries to resolve a failure.

Diagnostic information is provided through the
CLI and existing GStreamer logging mechanisms.

Hardware and kernel resources remain shared
with the target system.

Runtime isolation therefore reduces software
configuration interference but cannot eliminate
all hardware or kernel-level failure risks.

## 18. Source Organization

The functional compatibility implementation is
organized into an ordered series of targeted
patches.

| Patch | Responsibility |
|---|---|
| `h264-compatibility.patch` | Hardware decoder registration |
| `capture-initialization.patch` | Initial CAPTURE configuration |
| `empty-buffer-handling.patch` | Empty CAPTURE buffer processing |
| `format-epoch-management.patch` | Format initialization state |
| `session-lifecycle.patch` | Controlled session transition |
| `drain-flow-integrity.patch` | Drain completion and state integrity |
| `modification-notices.patch` | Original source modification notices |

The patch application order is defined in:

    source/patches/series

The final patch provides licensing notices and does
not introduce functional decoder behavior.

The complete corresponding source distribution
includes the exact source base required to apply
the patch series and build the native plugin.

The repository also provides the source code of
the original GROTAXE runtime components.

## 19. Design Boundaries

GROTAXE MVX v0.1.0 deliberately maintains a
limited and validated compatibility scope.

The release focuses on:

- Linux riscv64.
- GStreamer 1.24.2.
- The validated Linlon MVX hardware interface.
- H.264 decoding.
- NV12 output.
- MMAP buffer operation.
- Validated fixed and dynamic resolution scenarios.
- Controlled single-pipeline decoding tests.

The compatibility layer does not establish
general support for every RISC-V multimedia
accelerator.

The release does not claim validated:

- HEVC hardware decoding.
- Hardware video encoding.
- DMA-BUF zero-copy pipelines.
- Multi-session concurrent hardware decoding.
- Arbitrary application integration.
- Exhaustive seek and flush behavior.
- All advertised decoder profiles and levels.
- Multi-hour or production-scale reliability.

The architecture is intended to preserve the
original multimedia environment while providing
a targeted, explicitly selected compatibility
implementation.

See [Limitations](LIMITATIONS.md) for the
complete release boundaries.

## 20. Related Documentation

- [Product Overview](OVERVIEW.md)
- [Hardware](HARDWARE.md)
- [Compatibility](COMPATIBILITY.md)
- [Installation](INSTALLATION.md)
- [Usage](USAGE.md)
- [Build](BUILD.md)
- [Benchmarks](BENCHMARKS.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Validation](VALIDATION.md)
- [Stability](STABILITY.md)
- [Achievements](ACHIEVEMENTS.md)
- [Limitations](LIMITATIONS.md)
- [Troubleshooting](TROUBLESHOOTING.md)
- [Security](../SECURITY.md)
- [Licensing](../LICENSING.md)
- [Third-party Components](../THIRD_PARTY.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original GROTAXE components are licensed under the MIT
License. GStreamer-derived components retain their
applicable LGPL terms.
