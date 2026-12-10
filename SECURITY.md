# GROTAXE MVX — Security Policy

**Runtime Security, Distribution Integrity and Responsible Disclosure**

Version: 0.1.0
Developer: GROTAXE

---

## Contents

- [Security overview](#1-security-overview)
- [Supported release](#2-supported-release)
- [Security architecture](#3-security-architecture)
- [Privilege model](#4-privilege-model)
- [Installation protection](#5-installation-protection)
- [Distribution integrity](#6-distribution-integrity)
- [Runtime integrity](#7-runtime-integrity)
- [GStreamer registry isolation](#8-gstreamer-registry-isolation)
- [Application execution boundaries](#9-application-execution-boundaries)
- [Hardware device access](#10-hardware-device-access)
- [Hardware session protection](#11-hardware-session-protection)
- [Memory and resource safeguards](#12-memory-and-resource-safeguards)
- [Thermal safeguards](#13-thermal-safeguards)
- [Untrusted media](#14-untrusted-media)
- [External dependency security](#15-external-dependency-security)
- [Privacy and local data](#16-privacy-and-local-data)
- [Release security verification](#17-release-security-verification)
- [Security limitations](#18-security-limitations)
- [Responsible deployment](#19-responsible-deployment)
- [Reporting a vulnerability](#20-reporting-a-vulnerability)
- [Disclosure policy](#21-disclosure-policy)
- [Security checklist](#22-security-checklist)

---

## 1. Security Overview

GROTAXE MVX is a userspace hardware decoder
compatibility layer for the GStreamer
Video4Linux2 subsystem on native RISC-V Linux.

Its security-oriented design emphasizes
controlled deployment, explicit runtime
configuration, integrity verification and
preservation of the original system multimedia
environment.

The product is designed to avoid unnecessary
privileged operations and global system
modifications.

Its security mechanisms include:

- Native artifact integrity verification.
- Package inventory verification.
- User-owned installation directories.
- Installation destination validation.
- Controlled plugin selection.
- Private GStreamer registry management.
- Explicit hardware access requirements.
- Controlled hardware session transitions.
- Bounded functional self-tests.
- Preservation of existing system components.

These mechanisms reduce specific deployment
and runtime risks.

They do not constitute a complete application
sandbox, formal security verification or
comprehensive vulnerability assessment.

## 2. Supported Release

This security policy describes the following
product version:

| Version | Security policy applicability |
|---|---|
| 0.1.0 | Covered by this document |

The release targets the validated Linux
riscv64 environment with GStreamer 1.24.2
and the compatible Linlon MVX hardware
decoder.

Security and compatibility properties may
depend on the target operating system,
kernel, firmware and external libraries.

No fixed security maintenance period or
guaranteed vulnerability remediation
deadline is established by this document.

## 3. Security Architecture

GROTAXE MVX operates within the executing
user's existing Linux security context.

The product separates its installed native
compatibility plugin from the system-wide
GStreamer plugin installation.

```mermaid
flowchart TD
    USER["Unprivileged Linux user"]
    CLI["GROTAXE MVX runtime"]
    VERIFY["Integrity and compatibility checks"]
    REGISTRY["Private GStreamer registry"]
    PLUGIN["Verified compatibility plugin"]
    SYSTEM["Existing system libraries"]
    DRIVER["Shared Linux V4L2 driver"]
    HW["Hardware decoder"]

    USER --> CLI
    CLI --> VERIFY
    VERIFY --> REGISTRY
    REGISTRY --> PLUGIN
    PLUGIN --> SYSTEM
    PLUGIN --> DRIVER
    DRIVER --> HW
```

The diagram represents logical runtime
responsibilities.

It does not represent isolated operating-system
security domains.

The kernel driver, hardware resources and
system libraries remain part of the target
environment.

## 4. Privilege Model

The installer and runtime are designed for
unprivileged user-space operation.

Normal installation does not require root.

The runtime does not perform automatic
privilege escalation.

The application launched through the CLI
retains the permissions of the executing
user.

The product does not automatically:

- Add users to privileged groups.
- Grant access to hardware devices.
- Modify device access control lists.
- Change system security policies.
- Install kernel modules.
- Modify system-wide services.
- Replace operating-system libraries.
- Disable platform security controls.

Required hardware access must already be
available under the target system's security
configuration.

Running multimedia applications with elevated
privileges solely to bypass an access failure
is not recommended.

## 5. Installation Protection

The installation manager verifies the
expected package contents and destination
conditions.

Its checks include:

- Required package inventory.
- Packaged file checksums.
- Native plugin identity.
- Ownership of installation directories.
- Relevant directory permissions.
- Expected file and directory structure.
- Existing installation conflicts.
- Conflicting command entries.

Group-writable or world-writable installation
directories are not accepted by the
installation policy.

The package is installed into a suitable
user-owned prefix.

A dedicated protected prefix can reduce
conflicts with unrelated user-installed
software.

The installer does not silently overwrite
an existing GROTAXE MVX installation.

The uninstaller checks the installed package
and expected command entry before removal.

It is designed to preserve unrelated files
within the selected prefix.

### Local filesystem threat model

The installation checks provide protection
against the evaluated accidental conflicts,
unsafe permissions and invalid package states.

They do not provide comprehensive protection
against a malicious process executing with
the same user permissions.

They are not represented as a formally
race-free filesystem security mechanism.

Operators should not install the package
into directories controlled by untrusted
users or applications.

See [Installation](docs/INSTALLATION.md).

## 6. Distribution Integrity

The binary and corresponding source
distributions are accompanied by SHA-256
checksums.

When both release archives and the release
manifest are present in the same directory:

```bash
sha256sum -c SHA256SUMS
```

When downloading only one archive, compare
its checksum against the corresponding
published digest.

The extracted package contains its own
file-integrity manifest.

Verify the extracted package before
executing installation scripts:

```bash
sha256sum -c SHA256SUMS
```

If an expected checksum differs, stop
and investigate.

Do not modify a checksum manifest to make
an incorrect package pass verification.

### Integrity is not authentication

SHA-256 establishes content equality
against an expected digest.

A checksum does not independently establish
the identity of the publisher.

If an attacker can replace both an artifact
and its expected checksum, checksum
verification alone cannot establish
authenticity.

The v0.1.0 distribution does not claim
a cryptographically signed release chain.

Obtain the release artifacts and their
checksums through the trusted project
distribution.

## 7. Runtime Integrity

The GROTAXE MVX runtime verifies the native
compatibility plugin against its expected
SHA-256 digest.

The installed CLI provides:

```bash
grotaxe-mvx verify
```

Additional compatibility checks are available:

```bash
grotaxe-mvx check
grotaxe-mvx doctor
```

These examples assume that the installed
CLI is available in PATH.

The runtime confirms that the registered
hardware decoder resolves to the intended
installed compatibility plugin.

A native plugin checksum mismatch is a
condition requiring investigation.

The expected plugin checksum is documented
in [Architecture](docs/ARCHITECTURE.md)
and the source integrity manifest:

[source/manifests/expected-plugin.sha256](source/manifests/expected-plugin.sha256)

Plugin integrity verification does not
independently authenticate all external
libraries loaded by the application.

It also does not replace operating-system
security maintenance.

## 8. GStreamer Registry Isolation

The runtime uses a private GStreamer
registry and explicitly selected plugin
search configuration.

The private cache normally resides under:

```text
${XDG_CACHE_HOME:-$HOME/.cache}/grotaxe-mvx
```

The runtime checks the private cache
directory's relevant ownership and
permission requirements.

The private directory uses protected
user-only access permissions.

The registry identity incorporates relevant
runtime properties.

This allows compatible registry reuse
while reducing unintended interaction
with the standard GStreamer registry.

The system-wide GStreamer plugin remains
available outside the configured runtime.

The private registry is not a separate
security domain.

Applications and files controlled by the
same user remain within that user's
security context.

The cache must not be shared with
untrusted users.

## 9. Application Execution Boundaries

The CLI provides an explicit application
execution mechanism:

```bash
grotaxe-mvx run -- PROGRAM ARGUMENTS
```

This prepares the required GStreamer
environment before executing the
requested program.

The launched program can perform any
operation permitted by the executing
user's security context.

The runtime is not a command restriction
mechanism.

It does not restrict arbitrary application
filesystem access, network access or
process creation.

Only trusted applications should be
launched through the runtime.

Process-local environment configuration
can be inherited by child processes.

It does not modify the parent shell's
environment automatically.

Do not globally export the compatibility
plugin path when explicit runtime
selection is sufficient.

See [Usage](docs/USAGE.md).

## 10. Hardware Device Access

The validated hardware decoder is
accessible through:

```text
/dev/video0
```

The runtime requires appropriate access
to the reference device.

Device permissions remain under the
control of the operating system and
its administrator.

The product does not automatically
grant additional hardware permissions.

Do not make video devices or DMA memory
interfaces world-writable to work around
an access failure.

Inspect the platform's existing device
ownership, group membership and access
policy.

The validated hardware decoding path uses
V4L2 MMAP buffer operation.

The product does not require indiscriminate
access to all DMA heaps.

Required permissions may differ between
hardware and driver implementations.

See [Troubleshooting](docs/TROUBLESHOOTING.md).

## 11. Hardware Session Protection

The native compatibility implementation
includes controlled hardware session
lifecycle management.

Its functional safeguards include:

- Appropriate initial CAPTURE configuration.
- Targeted empty-buffer handling.
- Bounded empty-buffer retry behavior.
- Explicit format initialization state.
- Accepted decoder drain completion states.
- Pending frame accounting.
- Controlled hardware session closure.
- Process-local descriptor verification.
- Hardware session reopening.
- Failure-state handling.

These mechanisms reduce the risk of
continuing decoding in an unexpected
or inconsistent hardware state.

The validated session closure requires
the expected matching device descriptors
to be released before reopening.

A failed mandatory transition condition
prevents successful transition acceptance.

These are functional integrity mechanisms.

They do not establish protection against
every malicious media input, driver defect
or kernel-level vulnerability.

## 12. Memory and Resource Safeguards

The functional self-test includes an
available-CMA precondition.

The configured threshold is:

    160 MiB

This is a conservative test safeguard.

It is not a universal minimum hardware
memory requirement.

The self-test also includes bounded
pipeline execution and exact reference
output comparison.

The product does not automatically:

- Reconfigure CMA.
- Modify kernel memory parameters.
- Globally drop filesystem caches.
- Reserve additional system memory.
- Terminate unrelated applications.

The accepted validation workloads
demonstrate recovery of the observed
CMA allocation state and DMA-BUF
inventory.

These results apply to the tested
workloads and resource observations.

They do not establish universal
absence of memory leaks or resource
management vulnerabilities.

See [Stability](docs/STABILITY.md).

## 13. Thermal Safeguards

The functional self-test checks
applicable readable thermal sensors.

The configured thermal guard is:

    85 degrees Celsius

This is a software test precondition.

It is not a certified maximum
operating temperature of the board,
processor or video decoder.

The self-test's thermal precondition
does not represent continuous thermal
enforcement for every application.

Arbitrary programs executed through
the run command remain responsible
for their own operational requirements.

The product does not alter the
system's thermal protection policies.

Operators must maintain appropriate
hardware cooling and monitor
workload-specific conditions.

## 14. Untrusted Media

Multimedia decoding processes complex
encoded data.

Malformed or deliberately crafted
media can exercise unexpected software,
firmware or driver behavior.

GROTAXE MVX relies on external
GStreamer components, the Linux
kernel and hardware firmware.

A vulnerability in one of these
components may affect the complete
decoding pipeline.

The release does not claim:

- Exhaustive malformed-media testing.
- Comprehensive codec fuzzing.
- Protection against all malicious streams.
- Formal verification of the decoder.
- Isolation from kernel-level vulnerabilities.

Use trusted test media during initial
hardware acceptance.

Applications processing untrusted media
should apply appropriate external
security controls and least-privilege
deployment practices.

The GROTAXE MVX runtime is not a
substitute for those controls.

## 15. External Dependency Security

The native compatibility plugin
depends on the existing system
multimedia environment.

Relevant external components include:

- GStreamer.
- GLib and GObject.
- GNU libc.
- Device discovery libraries.
- Video4Linux libraries.
- Transitive shared-library dependencies.
- Linux kernel and V4L2 infrastructure.
- Device firmware.

These components retain their
respective licenses and maintenance
processes.

GROTAXE MVX does not independently
maintain or replace all external
dependencies.

Security updates should be obtained
from the appropriate distribution
or component provider.

Following relevant system updates,
verify the runtime and perform a
short functional decoding test.

Do not automatically downgrade
security updates to resolve an
uninvestigated compatibility failure.

See [Third-party Components](THIRD_PARTY.md).

## 16. Privacy and Local Data

The supplied installation and runtime
management components are designed for
local operation.

They do not implement a dedicated
project telemetry or analytics service.

The product does not require a GROTAXE
account for local decoding.

The runtime does not automatically
upload test media or diagnostic reports.

Applications launched through the CLI
may implement their own network or
data-processing behavior.

Such behavior is outside the runtime's
privacy guarantees.

### Diagnostic information

Diagnostic output may contain:

- Local filesystem paths.
- Operating-system information.
- Hardware identification.
- User identity and permissions.
- Device configuration.
- Installed library information.
- Application pipeline information.

Review diagnostic information before
sharing it publicly.

### User-generated media

The runtime can process media supplied
by the executing user or application.

The relevant application and selected
output sink determine whether decoded
media is rendered, transmitted, stored
or discarded.

Use a protected working directory for
sensitive media.

Prefer synthetic test streams when
preparing public issue reports.

### Registry cache

The private registry remains on the
local filesystem.

The normal uninstaller retains registry
cache data as documented.

The registry is not intended to
contain user media.

## 17. Release Security Verification

The release preparation process includes
integrity and privacy-oriented checks.

The relevant verification areas include:

- Native plugin SHA-256 identity.
- Package file integrity.
- Source distribution integrity.
- ELF dependency resolution.
- Embedded runtime library path inspection.
- Public source and documentation review.
- Known sensitive identifier screening.
- Controlled installation and removal.
- Preservation of inspected system components.

The native plugin does not contain
embedded RPATH or RUNPATH entries.

The release does not distribute
proprietary device firmware.

The security verification process
is an engineering release-quality
measure.

It does not constitute third-party
security certification.

Automated pattern scanning cannot
guarantee the detection of every
possible secret or sensitive identifier.

## 18. Security Limitations

GROTAXE MVX does not provide:

- An operating-system sandbox.
- Hardware virtualization.
- Kernel-level security isolation.
- Mandatory access-control enforcement.
- Network isolation.
- Application command restrictions.
- Protection against malicious same-user processes.
- Comprehensive vulnerability detection.
- Formal software security verification.
- A digitally signed release chain.
- Certified security or availability guarantees.

The compatibility implementation
operates through shared kernel
and hardware resources.

A driver or firmware failure may
affect the wider system.

Security-sensitive deployments require
additional workload-specific analysis
and appropriate system-level controls.

See [Limitations](docs/LIMITATIONS.md).

## 19. Responsible Deployment

Operators should:

1. Obtain the release from a trusted source.
2. Verify archive checksums before extraction.
3. Verify the extracted package.
4. Use a protected user-owned installation prefix.
5. Avoid unnecessary elevated privileges.
6. Maintain operating-system security updates.
7. Verify correct native plugin selection.
8. Start with short trusted test streams.
9. Monitor hardware and resource conditions.
10. Investigate unexpected driver errors.
11. Protect sensitive media and diagnostic logs.
12. Apply additional application-level controls when needed.

Deployment security depends on the
complete operating environment.

The compatibility layer alone cannot
establish the security of an
arbitrary multimedia application.

## 20. Reporting a Vulnerability

Security-related reports should be
submitted through a private reporting
channel where one is available.

If the project's GitHub private
vulnerability reporting feature is
enabled, use that facility.

If a private reporting facility
is unavailable, request an appropriate
private reporting channel through
the project's public contact mechanism.

Do not publish an active exploit,
private credentials, sensitive logs
or confidential media in a public
issue.

### Recommended report information

A useful vulnerability report includes:

```text
Affected GROTAXE MVX version:
Affected component:
Hardware platform:
Operating system:
Kernel version:
GStreamer version:
Description of the vulnerability:
Expected security behavior:
Observed security behavior:
Required privileges:
Potential impact:
Reproduction conditions:
Relevant sanitized diagnostic information:
Suggested mitigation, if available:
```

Provide the smallest reproducible
test case that demonstrates the
reported problem.

Avoid including unrelated personal
or system information.

If the suspected vulnerability affects
an external component, identify that
component where possible.

## 21. Disclosure Policy

The project encourages responsible,
coordinated vulnerability disclosure.

Security findings should be evaluated
according to their affected component,
reproducibility and potential impact.

A reported problem may originate
from the compatibility implementation,
runtime tooling or an external
dependency.

Issues involving external software,
firmware or hardware may require
coordination with the corresponding
maintainer.

This policy does not establish a
fixed response deadline, guaranteed
remediation period or financial
bug bounty.

Disclosure should minimize unnecessary
exposure of affected users and
systems.

Public security information should
avoid revealing private diagnostic
data.

## 22. Security Checklist

- [ ] Obtain release files from a trusted distribution.
- [ ] Verify SHA-256 checksums.
- [ ] Inspect and verify the extracted package.
- [ ] Install into a protected user-owned prefix.
- [ ] Execute without unnecessary privileges.
- [ ] Verify native plugin integrity.
- [ ] Confirm process-local plugin selection.
- [ ] Confirm appropriate device permissions.
- [ ] Maintain system security updates.
- [ ] Use trusted initial test media.
- [ ] Monitor memory and thermal conditions.
- [ ] Investigate relevant driver failures.
- [ ] Sanitize diagnostic information before sharing.
- [ ] Apply application-specific security controls.
- [ ] Report security vulnerabilities responsibly.

---

## Related Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Installation](docs/INSTALLATION.md)
- [Usage](docs/USAGE.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Validation](docs/VALIDATION.md)
- [Stability](docs/STABILITY.md)
- [Limitations](docs/LIMITATIONS.md)
- [Licensing](LICENSING.md)
- [Third-party Components](THIRD_PARTY.md)

---

GROTAXE MVX v0.1.0

Developed by GROTAXE.

Original documentation is licensed under the MIT License.
