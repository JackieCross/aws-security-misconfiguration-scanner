# Plan of Action and Milestones (POAM)
## AWS Security Misconfiguration Scanner

| Field | Detail |
|---|---|
| **System Name** | AWS Security Misconfiguration Scanner |
| **POAM ID** | SCANNER-001 |
| **Origin** | Internal Development Initiative |
| **Owner** | [Jackie Cross] |
| **Status** | In Progress |
| **NIST Control Mapping** | CM-6 (Configuration Settings), SI-2 (Flaw Remediation), RA-5 (Vulnerability Scanning) |

---

## Vulnerability / Gap Description

**Finding:** AWS environments lack automated, lightweight scanning for common security misconfigurations (public S3 buckets, unencrypted EBS volumes, overly permissive security groups). Manual audits are time-consuming and inconsistent.

**Risk:** Misconfigured cloud resources can lead to data exposure, unauthorized access, and compliance violations under NIST SP 800-53 and FedRAMP.

**Severity:** Medium

---

## Remediation Plan

Develop an automated, read-only Python scanner that identifies the following misconfigurations:

| # | Check | NIST Control | Status | Target Date |
|---|---|---|---|---|
| 1 | S3 Bucket Public Access | AC-3 (Access Enforcement) | ✅ Complete | [5/18/2026] |
| 2 | EBS Volume Encryption | SC-28 (Protection of Information at Rest) | 🔲 Pending | [Today + 3 Days] |
| 3 | Security Group Overly Permissive (0.0.0.0/0) | CM-7 (Least Functionality) | 🔲 Pending | [Today + 6 Days] |
| 4 | IAM User MFA Status | IA-2 (Identification and Authentication) | 🔲 Backlog | [Today + 10 Days] |
| 5 | CloudTrail Logging Enabled | AU-2 (Audit Events) | 🔲 Backlog | [Today + 14 Days] |

---

## Milestones

| Milestone | Description | Target Date | Status |
|---|---|---|---|
| M1 | Repository created, skeleton code pushed | [5/18/2026] | ✅ Complete |
| M2 | S3 public access check implemented and tested | [5/18/2026] | ✅ Complete |
| M3 | EBS encryption check implemented and tested | [Today + 3 Days] | 🔲 Pending |
| M4 | Security Group check implemented and tested | [Today + 6 Days] | 🔲 Pending |
| M5 | All checks consolidated into single report | [Today + 8 Days] | 🔲 Pending |
| M6 | README finalized with screenshots and usage guide | [Today + 10 Days] | 🔲 Pending |
| M7 | Project complete — portfolio ready | [Today + 14 Days] | 🔲 Pending |

---

## Resources Required

| Resource | Type | Cost |
|---|---|---|
| AWS Free Tier Account | Infrastructure | $0 |
| Python 3.x | Language | $0 |
| Boto3 Library | SDK | $0 |
| VS Code | IDE | $0 |
| GitHub | Repository | $0 |

**Total Estimated Cost:** $0

---

## Comments / Notes

- This project serves dual purpose: skill development and portfolio demonstration
- All AWS operations are read-only — no risk to production environments
- Scanner aligns with CIS AWS Foundations Benchmark and NIST SP 800-53 controls
- Future enhancement: Auto-remediation capability (requires separate approval and write permissions)

---

*Last Updated: [5/18/2026]*