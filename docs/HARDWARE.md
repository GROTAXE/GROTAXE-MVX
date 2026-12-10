# GROTAXE MVX — Hardware Reference

**Reference Platform, Processor Architecture and Hardware Acceleration**

Version: 0.1.0  
Developer: GROTAXE

---

## Contents

- [Reference platform](#1-reference-platform)
- [Board specifications](#2-board-specifications)
- [Processor architecture](#3-processor-architecture)
- [RISC-V execution environment](#4-risc-v-execution-environment)
- [Hardware video processing unit](#5-hardware-video-processing-unit)
- [Other acceleration components](#6-other-acceleration-components)
- [Kernel and device interface](#7-kernel-and-device-interface)
- [Device firmware](#8-device-firmware)
- [Memory architecture](#9-memory-architecture)
- [Storage configuration](#10-storage-configuration)
- [CPU frequency configuration](#11-cpu-frequency-configuration)
- [Thermal configuration](#12-thermal-configuration)
- [Reference software environment](#13-reference-software-environment)
- [Hardware identification](#14-hardware-identification)
- [Hardware capability boundaries](#15-hardware-capability-boundaries)
- [Hardware references](#16-hardware-references)

---

## 1. Reference Platform

GROTAXE MVX v0.1.0 is validated on the Orange Pi RV2
single-board computer equipped with the Ky X1
system-on-chip and 8 GB of LPDDR4X memory.

The platform provides a native 64-bit RISC-V execution
environment and an integrated hardware video decoder
accessible through the Linux Video4Linux2 subsystem.

The reference board is manufactured by Shenzhen
Xunlong Software Co., Ltd.

The platform was selected because its existing
hardware video decoder provides an opportunity
to reduce CPU-intensive multimedia processing
through targeted software compatibility engineering.

The hardware configuration described in this document
serves as the reference environment for the project.

It is not a declaration of minimum hardware
requirements for every possible deployment.

## 2. Board Specifications

The following board-level characteristics are based
primarily on the Orange Pi RV2 X1 User Manual,
version 1.0.1.

| Component | Board specification |
|---|---|
| Product | Orange Pi RV2 |
| Processor | Ky X1 |
| CPU architecture | 64-bit RISC-V |
| CPU cores | 8 |
| Memory options | 2 GB, 4 GB or 8 GB LPDDR4X |
| Power management | P1 PMU |
| AI computing | Manufacturer-stated 2 TOPS |
| eMMC | Optional external eMMC module |
| SPI storage | 16 MB QSPI NOR flash |
| Removable storage | MicroSD |
| PCIe storage | Two M.2 M-Key slots |
| PCIe interface | PCIe 2.0 x2 per documented M.2 interface |
| Ethernet | Two Gigabit Ethernet ports |
| Ethernet controller | YT8531C |
| Wireless networking | Wi-Fi 5 |
| Bluetooth | Bluetooth 5.0 / BLE |
| Wireless module | AP6256 |
| USB 3.0 | Three host ports |
| USB 2.0 | Host/device interface |
| HDMI | HDMI 1.4, up to 1080p60 according to the user manual |
| Display interface | Four-lane MIPI DSI |
| Camera interfaces | Two four-lane MIPI CSI interfaces |
| Audio | 3.5 mm audio interface and HDMI audio |
| Expansion header | 26-pin header |
| Debug interface | Three-pin UART |
| Power input | USB Type-C, recommended 5 V / 5 A |
| Board dimensions | 89 x 56 mm |
| Listed board weight | 60 g |

Different external product descriptions may report
different display specifications.

This document follows the cited user manual for
the board-level HDMI specification.

The board interfaces listed above describe the
hardware platform, not the functionality supplied
by GROTAXE MVX.

The compatibility layer does not implement or
modify network, storage, camera, GPIO or display
drivers.

## 3. Processor Architecture

The Ky X1 provides eight 64-bit RISC-V CPU cores.

The reference environment identifies the processor
cores as members of the X60 core family.

The processor platform is related to the SpacemiT
K1/X60 family described in public technical
documentation.

The processor's relevant architectural characteristics
include:

- Native 64-bit RISC-V execution.
- Eight general-purpose CPU cores.
- Two CPU clusters.
- Integer and floating-point processing.
- RISC-V compressed instructions.
- RISC-V vector capabilities.
- Hardware-supported memory management.
- Linux application processor functionality.

Public documentation for the related SpacemiT
K1/X60 family describes RVA22 and RVV 1.0 support,
including vector processing with a 256-bit vector
length in supported configurations.

These family-level architectural descriptions
provide context. They do not establish that
every K1-family board is interchangeable with
the Ky X1 reference platform.

### Conceptual processor architecture

```mermaid
flowchart TD
    SOC["Ky X1 System-on-Chip"]
    C0["CPU cluster 0"]
    C1["CPU cluster 1"]
    VPU["Linlon MVX video processing"]
    GPU["PowerVR graphics"]
    AI["AI computing capabilities"]
    RAM["LPDDR4X memory"]

    SOC --> C0
    SOC --> C1
    SOC --> VPU
    SOC --> GPU
    SOC --> AI

    C0 --> RAM
    C1 --> RAM
    VPU --> RAM
    GPU --> RAM
    AI --> RAM
```

This diagram represents the major logical
processing components.

It does not describe the physical interconnect
topology, power domains or detailed silicon layout.

## 4. RISC-V Execution Environment

The distributed GROTAXE MVX plugin is compiled
natively for Linux riscv64.

Its ELF architecture characteristics are:

| Property | Value |
|---|---|
| ELF class | ELF64 |
| Endianness | Little-endian |
| Machine architecture | RISC-V |
| ABI | LP64D |
| Compressed instructions | RVC |
| Floating-point ABI | Double precision |
| Stack alignment | 16 bytes |
| Object type | Dynamically linked shared object |

The native artifact reports the following
RISC-V architecture attribute:

```text
rv64i2p1_m2p0_a2p1_f2p2_d2p2_c2p0_zicsr2p0_zifencei2p0_zmmul1p0
```

The artifact uses the standard RISC-V integer,
multiplication, atomic, floating-point and
compressed instruction capabilities reflected
in this attribute.

The hardware CPU vector extension is distinct
from the instruction requirements of the
distributed plugin.

The reference kernel has RISC-V vector support
enabled.

However, GROTAXE MVX does not claim that its
performance improvements originate from custom
RVV-optimized software decoding.

The principal acceleration mechanism is the
use of the existing hardware video processing
unit through V4L2.

### ABI considerations

The LP64D ABI uses 64-bit pointers and long
integers with a double-precision floating-point
calling convention.

The plugin must be loaded by a compatible
native RISC-V GStreamer runtime.

The distributed binary is not intended for
direct execution on ARM or x86 systems.

## 5. Hardware Video Processing Unit

The reference hardware contains a video
processing unit exposed by the Linlon MVX
Linux driver.

The hardware decoder is accessible through
the Video4Linux2 device infrastructure.

The validated device is:

```text
/dev/video0
```

The detected driver identifier is:

```text
mvx
```

The hardware device supports memory-to-memory
video processing and multi-planar streaming
capabilities.

### Validated GROTAXE MVX decoding interface

| Property | Value |
|---|---|
| Decoder technology | Linlon MVX |
| Driver identifier | mvx |
| Interface | Linux V4L2 |
| Processing model | Memory-to-memory |
| Input codec | H.264 / AVC |
| Input representation | Byte-stream |
| Input alignment | Access unit |
| Output pixel format | NV12 |
| Validated memory mode | MMAP |
| GStreamer decoder | v4l2h264dec |

The hardware video processing unit performs
the codec decoding operations.

The CPU remains responsible for application
execution, parsing, pipeline management,
device interaction, buffer lifecycle and
other userspace operations.

### Hardware capability versus release capability

Public technical documentation for the related
SpacemiT K1 platform describes a multimedia
subsystem with decoding capabilities extending
to 4K at 60 frames per second for several codecs.

Such specifications describe manufacturer-stated
hardware capabilities.

They must not be interpreted as verified
GROTAXE MVX functionality.

GROTAXE MVX v0.1.0 validates H.264 decoding
through the specific MVX interface on the
reference board.

The tested fixed resolutions include:

- 640 x 384.
- 1280 x 720.
- 1920 x 1080.

The tested frame-rate scenarios include
30 and 60 frames per second.

The validated dynamic resolution sequence is:

```text
1280x720 -> 1920x1080 -> 1280x720
```

The release does not claim validated 4K decoding,
hardware encoding or additional codec support.

## 6. Other Acceleration Components

The reference platform contains processing
components beyond the general-purpose CPU
and hardware video decoder.

### GPU

The hardware audit identifies a PowerVR Rogue
BXE-2-32 graphics component.

The GPU is separate from the Linlon MVX
video decoding path.

GROTAXE MVX does not modify the GPU driver
or provide OpenGL, OpenGL ES or Vulkan
acceleration.

The availability of a GPU kernel device does
not independently establish accelerated
userspace graphics support.

The evaluated system reported a software
rendering path for the inspected graphics
environment.

This does not prevent the independently
validated VPU decoding path from operating.

### AI computing

The Orange Pi RV2 documentation describes
CPU-integrated AI computing capability with
a stated performance of 2 TOPS.

This figure is not a measured result of
GROTAXE MVX.

The product does not perform neural-network
inference or enable a dedicated AI accelerator.

### JPEG and image processing

Camera image processing and JPEG acceleration
are distinct hardware functions.

The release does not implement or validate
their integration.

### Acceleration scope

| Processing component | GROTAXE MVX scope |
|---|---|
| General-purpose CPU | Native execution and pipeline management |
| Linlon MVX VPU | Validated H.264 decoding |
| PowerVR GPU | Outside scope |
| AI computing extensions | Outside scope |
| JPEG processing | Outside scope |
| Camera ISP | Outside scope |
| Hardware video encoder | Outside scope |

## 7. Kernel and Device Interface

The reference Linux kernel is:

```text
6.6.63-ky
```

The hardware decoding path uses the existing
kernel driver and device interfaces.

The product does not require a replacement
kernel module.

The reference device exposes the expected
V4L2 memory-to-memory and multi-planar
streaming interfaces.

The compatibility layer addresses device
capability interpretation and session behavior
within the GStreamer userspace framework.

### Hardware interaction model

```mermaid
flowchart TD
    APP["Native GStreamer application"]
    PLUGIN["GROTAXE MVX compatibility plugin"]
    V4L2["Linux V4L2 interface"]
    DRIVER["MVX kernel driver"]
    FW["Existing device firmware"]
    VPU["Hardware decoder"]
    CMA["Contiguous memory infrastructure"]

    APP --> PLUGIN
    PLUGIN --> V4L2
    V4L2 --> DRIVER
    DRIVER --> FW
    FW --> VPU
    DRIVER --> CMA
    CMA --> VPU
```

The product relies on the kernel driver to
provide the device operations required for
hardware video decoding.

A compatible CPU architecture alone is
insufficient.

The target system must also supply a
compatible decoder, driver, firmware and
memory-management environment.

## 8. Device Firmware

The reference hardware environment contains
the Linlon video processing firmware family
identified by:

```text
linlon-v52_v76-80-2
```

The H.264 decoder firmware file is:

```text
/lib/firmware/linlon-v52_v76-80-2/h264dec.fwb
```

The firmware is supplied by the existing
platform software environment.

GROTAXE MVX does not distribute, modify,
patch or replace this firmware.

The presence of additional firmware files
does not extend the validated codec scope
of GROTAXE MVX.

The H.264 firmware integrity was checked
during the validation campaign.

The release requires the hardware firmware
and associated kernel functionality to
be available before decoder use.

Firmware distribution and licensing remain
the responsibility of the corresponding
platform provider.

## 9. Memory Architecture

The reference board contains 8 GB of
LPDDR4X system memory.

The hardware video decoder shares system
memory resources through the existing
kernel memory-management infrastructure.

The reference kernel provides Contiguous
Memory Allocator support.

The observed total CMA configuration is:

```text
CmaTotal: 393216 kB
```

This corresponds to 384 MiB.

The inspected named CMA area is:

```text
linux,cma
```

A representative allocation snapshot
from the validation environment contains:

| CMA property | Observed value |
|---|---:|
| Allocation bitmap units | 98,304 |
| Order per bit | 0 |
| Used bitmap units | 2,360 |
| Maximum contiguous free units | 95,232 |

These values describe an observed test
environment, not a required fixed memory
state for every system.

Actual free CMA capacity depends on
system activity and memory allocation.

The project validates resource recovery
using CMA allocation snapshots and bitmap
comparisons.

The DMA-BUF inventory is also checked
before and after the accepted tests.

GROTAXE MVX does not reserve additional
CMA memory automatically.

It does not modify the device tree,
kernel boot arguments or system memory
management policies.

### MMAP operation

The validated V4L2 decoding path uses
MMAP for both OUTPUT and CAPTURE queues.

This provides the tested memory access
and buffer management model.

MMAP operation is not equivalent to a
verified end-to-end zero-copy pipeline.

### Memory requirements

The 8 GB configuration is the validated
hardware configuration.

Operation on 2 GB or 4 GB variants has
not been validated.

The hardware configuration, application
workload, stream properties and available
CMA memory all influence practical
memory requirements.

No universal minimum RAM configuration
is established by this release.

## 10. Storage Configuration

The reference operating system is hosted
on a 64 GB eMMC module.

Additional SSD storage is used for
development data, source compilation,
test assets and engineering verification.

The release package does not depend on
these development storage locations.

The installed runtime contains the native
plugin and its accompanying user-space
components.

Approximate distribution sizes are:

| Distribution | Observed size |
|---|---:|
| Compressed binary package | 192 KiB |
| Packaged runtime disk usage | 532 KiB |
| Compressed source package | 8 MiB |

These figures do not include system
libraries, kernel drivers, device firmware
or generated registry files.

Build and validation operations require
additional temporary storage.

Performance measurements use a non-rendering
output sink and do not write decoded
raw video frames to disk.

This reduces the influence of storage
write throughput on the decoding
performance comparison.

## 11. CPU Frequency Configuration

The reference performance measurements
were conducted with all eight CPU cores
configured to operate at a fixed
frequency of 1.6 GHz.

The reference CPU frequency governor is:

```text
userspace
```

The configured test frequency is:

```text
1600000 kHz
```

This controlled configuration improves
the comparability of CPU and hardware
decoder measurements.

The frequency configuration is a test
environment property.

It is not automatically applied by
GROTAXE MVX.

The installer and runtime do not
modify CPU frequency governors,
voltage settings or thermal policies.

The performance evaluation does not
claim additional speedup from CPU
overclocking.

Results obtained under different
frequency governors or thermal
conditions may differ.

## 12. Thermal Configuration

Two thermal configurations are used
within the validation campaign.

### Performance benchmarks

The comparative decoding benchmarks
use passive cooling through copper
heatsinks.

No active cooling fan is used during
the recorded benchmark series.

The observed peak CPU-cluster sensor
readings are:

| Decoder path | Observed peak temperature |
|---|---:|
| Software decoding | 61 degrees Celsius |
| Hardware decoding | 58 degrees Celsius |

These readings are observations from
the measured benchmark workloads.

They are not controlled measurements
of device power consumption or heat
dissipation.

### Continuous stability evaluation

The continuous stability evaluation
uses copper heatsinks and active
fan cooling.

The recorded maximum CPU-cluster
sensor reading during the principal
stability workloads is 45 degrees
Celsius.

The stability workloads and comparative
performance benchmarks use different
execution conditions.

Their temperatures should not be
compared as a controlled measurement
of cooling system effectiveness.

### Thermal safeguards

The CLI self-test performs a thermal
precondition check.

The configured test guard uses an
85-degree Celsius threshold for
readable thermal sensors.

This is a software test safeguard.

It is not a certified maximum
operating temperature for the board
or the video processing unit.

## 13. Reference Software Environment

| Component | Reference configuration |
|---|---|
| Operating system | Ubuntu 24.04.5 LTS |
| Architecture | riscv64 |
| Kernel | 6.6.63-ky |
| C library | GNU libc 2.39 |
| GStreamer | 1.24.2 |
| GStreamer source base | gst-plugins-good1.0 |
| Source package version | 1.24.2-1ubuntu1.10 |
| Compiler | GCC 13.3.0 |
| Linker | GNU ld 2.42 |
| Build configuration | Meson 1.3.2 |
| Build execution | Ninja 1.11.1 |
| Runtime interpreter | Bash |
| Installation manager | Python 3 standard library |

The reference software environment
provides both the native application
runtime and the hardware decoding
interface.

The source build environment is
separate from the installed runtime.

Runtime operation does not require
the development SDK.

Successful post-reboot operation was
also confirmed following a system
package update that included GLIBC
and GStreamer Base maintenance updates.

This demonstrates compatibility with
the specific updated environment
included in the validation campaign.

It does not guarantee compatibility
with every future distribution update.

## 14. Hardware Identification

The following read-only commands
can help identify the target system.

### CPU architecture

```bash
uname -m
lscpu
```

### Operating system and kernel

```bash
cat /etc/os-release
uname -r
```

### V4L2 device identification

```bash
ls -l /dev/video*
cat /sys/class/video4linux/video0/name
```

When v4l2-ctl is available:

```bash
v4l2-ctl --device=/dev/video0 --all
v4l2-ctl --device=/dev/video0 --list-formats-out
v4l2-ctl --device=/dev/video0 --list-formats
```

These queries inspect the reference
device without configuring a decoding
pipeline.

Device numbering can vary between
hardware and kernel configurations.

The v0.1.0 runtime uses the validated
reference device path.

### Memory information

```bash
grep -E '^(MemTotal|MemAvailable|CmaTotal|CmaFree):' \
    /proc/meminfo
```

### CPU frequency information

```bash
for policy in /sys/devices/system/cpu/cpufreq/policy*; do
    printf '\n%s\n' "$policy"

    for field in \
        scaling_governor \
        scaling_cur_freq \
        scaling_min_freq \
        scaling_max_freq
    do
        if [ -r "$policy/$field" ]; then
            printf '%s: ' "$field"
            cat "$policy/$field"
        fi
    done
done
```

### Thermal information

```bash
for zone in /sys/class/thermal/thermal_zone*; do
    if [ -r "$zone/type" ] && [ -r "$zone/temp" ]; then
        printf '%s: ' "$(cat "$zone/type")"
        cat "$zone/temp"
    fi
done
```

Linux thermal sensor values commonly
use millidegrees Celsius.

### GROTAXE MVX diagnostics

```bash
grotaxe-mvx --build-info
grotaxe-mvx check
grotaxe-mvx doctor
```

These commands assume that the installed
CLI is available in PATH.

## 15. Hardware Capability Boundaries

GROTAXE MVX is a compatibility layer
for a specific hardware decoding
interface.

It is not a general-purpose hardware
enablement package for the Orange Pi RV2.

The project does not enable every
accelerator available on the SoC.

The validated hardware configuration
establishes a reproducible reference
for the documented test results.

Other RISC-V devices may use different:

- CPU instruction extensions.
- Video decoder hardware.
- Kernel driver implementations.
- Firmware interfaces.
- V4L2 capabilities.
- Memory allocation mechanisms.
- Device access configurations.

A shared CPU architecture or related
SoC family does not independently
establish decoder compatibility.

Additional hardware platforms require
their own functional validation.

See [Compatibility](COMPATIBILITY.md)
and [Limitations](LIMITATIONS.md).

## 16. Hardware References

### Primary board documentation

- [Orange Pi RV2 Wiki](http://www.orangepi.org/orangepiwiki/index.php/Orange_Pi_RV2)
- [Orange Pi RV2 product page](https://www.orangepi.org/html/hardWare/computerAndMicrocontrollers/details/Orange-Pi-RV2.html)
- OrangePi RV2 X1 User Manual, version 1.0.1,
  sections 1.1-1.5 and 2.1.
- [Orange Pi build system](https://github.com/orangepi-xunlong/orangepi-build)

### Processor family documentation

- [SpacemiT K1 technical documentation](https://github.com/spacemit-com/docs-chip/blob/main/en/key_stone/k1/k1_docs/k1_ds.md)
- [Debian RISC-V platform documentation](https://wiki.debian.org/RISC-V/)

### Operating system documentation

- [Canonical: Ubuntu developer images for Orange Pi RV2](https://canonical.com/blog/ubuntu-developer-images-now-available-for-orangepi-rv2-a-low-cost-risc-v-sbc)

### Additional platform information

- [CNX Software: Orange Pi RV2 hardware overview](https://www.cnx-software.com/2025/03/08/orange-pi-rv2-low-cost-risc-v-sbc-ky-x1-octa-core-soc-2-tops-ai-accelerator/)

Manufacturer documentation describes
the platform specifications.

Project-specific functional and
performance results are based on
GROTAXE MVX validation measurements.

For these results, refer to:

- [Benchmarks](BENCHMARKS.md)
- [Test Methodology](TEST_METHODOLOGY.md)
- [Validation](VALIDATION.md)
- [Stability](STABILITY.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed
under the MIT License.
