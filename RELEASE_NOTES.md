# GROTAXE MVX v0.1.0 — Initial Public Release

**RISC-V Hardware Decoder Compatibility Layer**

GROTAXE MVX introduces a validated H.264 hardware
decoding path for GStreamer on native RISC-V Linux
systems equipped with the compatible Linlon MVX
video processing unit.

The release combines multimedia compatibility
engineering, hardware session management,
native RISC-V compilation and evidence-based
performance optimization in a standalone
open-source distribution.

## Release highlights

| Metric | Result |
|---|---:|
| Maximum decoding speedup | **4.05x** |
| Maximum CPU time reduction | **90.18%** |
| Mean CPU time reduction | **79.05%** |
| Highest median throughput | **143.39 FPS** |
| Bit-exact validated frames | **21,900** |
| Successful dynamic session transitions | **166** |
| Full regression matrix | **12 / 12** |
| Final package validation | **300 / 300 frames** |

## What is included

- Native Linux riscv64 GStreamer compatibility plugin.
- Linlon MVX H.264 hardware decoding support.
- NV12 output and MMAP queue operation.
- Validated fixed and dynamic resolution decoding.
- Controlled hardware session lifecycle management.
- Standalone command-line interface.
- User-space installation and removal tooling.
- Private GStreamer registry management.
- Native plugin integrity verification.
- Hardware compatibility diagnostics.
- Reference-based functional self-testing.
- Complete corresponding source distribution.
- Public benchmark and validation datasets.
- Engineering, installation and licensing documentation.

## Performance results

| Scenario | Software FPS | MVX FPS | CPU time reduction |
|---|---:|---:|---:|
| 720p30 | 41.91 | 103.28 | 70.91% |
| 720p60 | 55.32 | 143.39 | 70.88% |
| 1080p30 | 26.49 | 93.55 | 81.33% |
| 1080p60 | 31.00 | 111.44 | 81.95% |
| 1080p30 High + B-frames | 22.44 | 90.88 | 90.18% |

The measurements use equivalent encoded inputs,
NV12 output and non-rendering pipelines on the
reference hardware.

The performance campaign uses passive copper cooling
and eight CPU cores at a fixed 1.6 GHz.

The reported CPU time reduction represents accumulated
processor execution time, not electrical power savings.

## Validation and reliability

The cumulative functional validation contains
21,900 byte-exact decoded frames across 37
successful frame-exact test sessions.

The tested dynamic workloads complete 166
successful hardware session transitions.

The principal 10-minute stability evaluation
processes 18,000 exact-output frames and
approximately 32.14 GB of decoded video data.

The observed CMA allocation state and DMA-BUF
inventory recover to their recorded baselines.

The stability workload uses active cooling
and differs from the throughput benchmark.

The final packaged distribution passes all
three functional acceptance scenarios.

These results describe the evaluated workloads
and do not constitute production-scale reliability
or independent third-party certification.

## Validated environment

| Component | Configuration |
|---|---|
| Hardware | Orange Pi RV2 |
| SoC | Ky X1 |
| Architecture | Linux riscv64 / LP64D |
| Memory | 8 GB |
| Operating system | Ubuntu 24.04.5 LTS |
| Kernel | 6.6.63-ky |
| GStreamer | 1.24.2 |
| Hardware decoder | Linlon MVX |
| Codec | H.264 |
| Output | NV12 |
| Queue memory mode | MMAP |

Other platforms and software environments
require separate compatibility evaluation.

## Release assets

### Binary distribution

`grotaxe-mvx-v0.1.0-linux-riscv64.tar.gz`

Approximately 192 KiB compressed.

Contains the native plugin, original runtime tooling,
installation manager and applicable licensing materials.

### Corresponding source distribution

`grotaxe-mvx-v0.1.0-source.tar.gz`

Approximately 8 MiB compressed.

Contains the exact Ubuntu GStreamer source base,
ordered compatibility patches, modification notices,
native build tooling and original runtime source.

### Integrity manifest

`SHA256SUMS`

Contains the expected SHA-256 digests of the
binary and corresponding source archives.

## SHA-256 checksums

### Binary archive

```text
7525828a9d7f7940d3b096ad242f3132576342b15f369dda6470c8b0da98cd56
```

### Source archive

```text
781ff10d43090fdd0cf514b58a3a02fe30b64d417164b7e44e07fa4ded1bb39f
```

### Native plugin

```text
417c54a0b3796c95d938b650abbba871681f7a5f19380188fdff8ef7a7128b40
```

The native plugin is 384,920 bytes.

Reference ELF Build ID:

```text
dc3ee1528fea9097e2034ea586ec9d74d4949618
```

Verify the downloaded archive and extracted package
before installation.

When both release archives and SHA256SUMS are
present in the same directory:

```bash
sha256sum -c SHA256SUMS
```

SHA-256 verifies artifact integrity rather
than publisher authenticity.

## Getting started

The binary distribution supports installation
into a suitable user-owned prefix without
root privileges.

After verifying and extracting the binary
distribution, a new dedicated installation
can be created with:

```bash
mkdir -m 700 "$HOME/.grotaxe-mvx"

./install.sh --prefix "$HOME/.grotaxe-mvx"

"$HOME/.grotaxe-mvx/bin/grotaxe-mvx" check
```

Run the installer from the verified extracted
binary distribution.

The target system must already provide the
compatible hardware driver, firmware and
system multimedia dependencies.

See the repository's Installation and Usage
documentation for complete instructions.

## Release boundaries

The release focuses on validated H.264 hardware
decoding through the existing MVX V4L2 interface.

HEVC, hardware encoding, 4K, High 10, end-to-end
zero-copy, arbitrary RISC-V hardware support and
extended concurrent workloads are not established
as validated release capabilities.

The runtime does not replace the system-wide
GStreamer plugin, Linux kernel or device firmware.

## Licensing

The corresponding source archive includes the
complete GPL 2.0, LGPL 2.0 and LGPL 2.1 reference
license texts alongside the original upstream
licensing and attribution materials.


Original GROTAXE components are licensed under
the MIT License.

The modified GStreamer component retains its
applicable original LGPL terms.

The release provides corresponding source,
original copyright and attribution notices,
and the applicable license texts.

External system libraries, kernel drivers and
device firmware retain their respective licenses.

## Documentation

The repository includes detailed product architecture,
hardware compatibility, installation and usage guides,
benchmark methodology, functional validation,
stability analysis, native build instructions,
licensing and security documentation.

## Acknowledgements

GROTAXE MVX builds upon the work of the GStreamer
community, Linux multimedia developers, RISC-V
ecosystem contributors and Ubuntu package maintainers.

---

**GROTAXE MVX v0.1.0**

Initial Public Release

Developed by **GROTAXE**

Copyright (c) 2026 GROTAXE — original components.
