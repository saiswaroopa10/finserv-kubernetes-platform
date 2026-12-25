# Container Image Security Scanning

## Objective
Scan container images using Trivy to identify known security vulnerabilities.

## Tool Used
- Trivy v0.77.0
- Docker
- Nginx container images

## Scan Results

| Severity | nginx:1.27 | nginx:stable |
|----------|------------|-------------|
| Critical | 12 | 1 |
| High | 207 | 82 |
| Medium | 354 | 167 |
| Low | 277 | 188 |
| Unknown | 39 | 26 |
| Total | 889 | 464 |

## Findings
The updated nginx:stable image showed approximately
47.8% fewer reported vulnerabilities than nginx:1.27.

However, the updated image still contains Critical and
High vulnerabilities that require further investigation.

## Security Actions
- Scanned container images using Trivy.
- Generated JSON vulnerability reports.
- Compared vulnerability counts between image versions.
- Identified the need to update vulnerable packages
  and investigate remaining findings.

## Conclusion
Container image scanning helps identify security risks
before images are deployed to Kubernetes.
