# GROTAXE MVX — Changelog

All notable public release changes are documented
in this file.

The project uses MAJOR.MINOR.PATCH version identifiers.

## [0.1.0] — Initial Public Release

The initial public release introduces GROTAXE MVX,
a native RISC-V hardware decoder compatibility layer
for GStreamer and Linlon MVX.

### Added

- Native Linux riscv64 compatibility plugin.
- GStreamer 1.24.2 integration.
- Validated H.264 hardware decoding.
- NV12 decoded output.
- V4L2 MMAP queue operation.
- Device-specific decoder capability handling.
- Initial CAPTURE configuration management.
- Controlled empty-buffer recycling.
- Format initialization state management.
- Hardware session closure and reopening.
- Decoder drain and state integrity.
- Process-local device descriptor verification.
- Validated HD/FHD/HD dynamic resolution transitions.
- Standalone GROTAXE MVX command-line interface.
- User-space installation and removal tooling.
- Private GStreamer registry management.
- Native plugin SHA-256 verification.
- Runtime compatibility checking.
- Detailed diagnostic reporting.
- Reference-based functional decoding self-tests.
- Native source reconstruction and compilation.
- Corresponding source distribution.
- Public performance and validation datasets.
- Technical, operational and licensing documentation.
- Security and responsible disclosure policy.

### Validated

- Orange Pi RV2 with Ky X1.
- Ubuntu 24.04.5 LTS.
- Linux kernel 6.6.63-ky.
- GStreamer 1.24.2.
- Representative H.264 Baseline, Main and High streams.
- Representative streams containing B-frames.
- Fixed resolutions through Full HD.
- Tested 30 and 60 FPS media configurations.
- 21,900 cumulative bit-exact decoded frames.
- 166 successful dynamic session transitions.
- 37 frame-exact test sessions.
- Full regression acceptance: 12 / 12 scenarios.
- Final distribution acceptance: 300 / 300 frames.
- Successful bounded stability evaluation.
- Observed CMA and DMA-BUF resource recovery.
- Runtime operation after system maintenance and reboot.
- Bit-exact native binary reproduction in the validated environment.

### Performance

The comparative benchmark campaign demonstrates:

- Up to 4.05x decoding speedup.
- Up to 90.18% accumulated CPU time reduction.
- 79.05% mean CPU time reduction across five scenarios.
- 143.39 FPS highest median decoding throughput.
- 111.44 FPS throughput in the Full HD 60 FPS scenario.

The measured results apply to the documented
reference platform and benchmark workloads.

### Distribution

- Native Linux riscv64 binary archive.
- Complete corresponding source archive.
- SHA-256 release integrity manifest.

### Licensing

Original GROTAXE components are licensed under
the MIT License.

The GStreamer-derived implementation retains its
applicable original LGPL terms.

Original attribution and licensing materials
are included in the distribution.

### Release scope

The initial public release focuses on H.264
hardware decoding using the validated MVX
device configuration.

Other codecs, hardware encoding, arbitrary
hardware platforms and extended production
workloads remain outside the validated scope.

---

## Related documentation

- [Project overview](README.md)
- [Release notes](RELEASE_NOTES.md)
- [Engineering achievements](docs/ACHIEVEMENTS.md)
- [Performance benchmarks](docs/BENCHMARKS.md)
- [Compatibility](docs/COMPATIBILITY.md)
- [Limitations](docs/LIMITATIONS.md)
- [Licensing](LICENSING.md)
