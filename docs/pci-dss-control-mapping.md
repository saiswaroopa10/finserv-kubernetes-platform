# PCI-DSS Security Control Mapping

## Overview
This document maps the security controls implemented in the FinServ Kubernetes Platform to relevant PCI-DSS v4.0.1 requirements.

The project demonstrates security practices in a local Kubernetes environment. It is an educational implementation and is not PCI-DSS certified.

## 1. Network Security
**PCI-DSS Requirement 1: Install and Maintain Network Security Controls**

Implemented controls:
- Created separate namespaces for Payments, Risk, Customer, and Platform.
- Applied default-deny NetworkPolicies.
- Allowed only required service-to-service communication.
- Restricted unnecessary network traffic.

## 2. Access Control
**PCI-DSS Requirement 7: Restrict Access to System Components and Cardholder Data**

Implemented controls:
- Configured Kubernetes RBAC roles and role bindings.
- Created separate developer, CI/CD, and namespace-admin permissions.
- Applied least-privilege access.
- Verified unauthorized operations were denied.

## 3. Authentication and Secrets Management
**PCI-DSS Requirement 8: Identify Users and Authenticate Access**

Implemented controls:
- Integrated HashiCorp Vault with Kubernetes authentication.
- Created service-account-based Vault access.
- Configured policies for restricted secret access.
- Used Vault Agent Injector to provide secrets to application pods.

Note: The local Vault instance uses development mode and is not suitable for production.

## 4. Vulnerability Management
**PCI-DSS Requirement 6: Develop and Maintain Secure Systems and Software**

Implemented controls:
- Used Trivy to scan container images.
- Reviewed vulnerability severity levels.
- Used non-root containers.
- Applied container security contexts.
- Configured read-only root filesystem and dropped Linux capabilities.

Note: Vulnerability findings remain and require remediation.

## 5. Container Image Integrity
**PCI-DSS Requirement 6: Develop and Maintain Secure Systems and Software**

Implemented controls:
- Used Cosign to sign container images.
- Verified image signatures using a public key.
- Stored the signed image in a local container registry.

## 6. Logging and Monitoring
**PCI-DSS Requirement 10: Log and Monitor All Access to System Components and Cardholder Data**

Implemented controls:
- Installed Prometheus for metrics collection.
- Configured Grafana dashboards.
- Installed Falco for runtime threat detection.
- Verified Falco detection of shell activity inside a container.

## 7. Incident Response
**PCI-DSS Requirement 12: Support Information Security with Organizational Policies and Programs**

Implemented controls:
- Prepared an incident response procedure.
- Documented suspicious container activity investigation.
- Included containment, evidence collection, and recovery steps.

## 8. Security Limitations

The current implementation is a local Kind cluster demonstration.

The following activities are still required for a real PCI-DSS assessment:
- Production-grade secrets management.
- Formal access reviews and audit evidence.
- Comprehensive vulnerability remediation.
- Secure infrastructure configuration and monitoring.
- Formal policies, procedures, and independent assessment.

## Conclusion

The FinServ Kubernetes Platform demonstrates practical security controls aligned with selected PCI-DSS v4.0.1 requirements through Kubernetes NetworkPolicies, RBAC, Vault, Trivy, Cosign, Prometheus, and Falco.

This project does not establish PCI-DSS compliance or certification.
