# AWS Security Misconfiguration Scanner

Automated AWS security scanner with read-only access. Identifies S3 bucket exposure, unencrypted EBS volumes, and overly permissive security groups. Built with Python and Boto3 for cloud security compliance.

## 🚧 Status
- ✅ S3 Public Access Check (Complete & Tested Locally)
- 🔲 EBS Encryption Check (Planned)
- 🔲 Security Group Overly Permissive Check (Planned)
- 🔲 IAM MFA Status Check (Backlog)

## Features
- Scans S3 buckets for public access policies
- Checks EBS volumes for encryption status (coming soon)
- Reviews Security Groups for overly permissive rules (0.0.0.0/0) (coming soon)
- Generates a simple text report of findings
- Read-only operations — no risk to production environments

## Tech Stack
- Python 3.12+
- Boto3 (AWS SDK)
- AWS IAM (Read-Only Permissions via `SecurityAudit` policy)

## Installation
1. Clone this repository
2. Install dependencies: `pip install boto3`
3. Configure your AWS credentials: `aws configure`
4. Run: `python scanner.py`

## Requirements
- AWS Free Tier Account
- AWS CLI installed and configured
- Python 3.7 or higher

## POAM
See [`POAM.md`](./POAM.md) for the full Plan of Action and Milestones tracking development progress and NIST control mappings.

## Disclaimer
This tool is for educational and auditing purposes only. It performs read-only operations and does not modify any AWS resources. Always test in a non-production environment first.

## License
None — All rights reserved. Portfolio project.