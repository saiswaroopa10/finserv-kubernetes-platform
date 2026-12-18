
# FinServ Digital - PCI-DSS v4.0 Compliance Mapping

## 1. Introduction

FinServ Digital is a fictional fintech company that processes approximately 180,000 daily transactions through 20 microservices and serves 2.4 million active users.

This document maps PCI-DSS v4.0 requirements to the security controls planned or implemented in our Kubernetes platform.

The objective is to protect cardholder data, restrict unauthorized access, monitor suspicious activities, and maintain a secure platform.

**Important:** This document is a technical control mapping for an educational project. It does not establish PCI-DSS certification or compliance. Formal compliance requires assessment of the complete cardholder data environment and supporting organizational controls.

## 2. PCI-DSS Requirement Mapping

| PCI-DSS Requirement | Requirement Summary | Kubernetes Security Controls |
|---|---|---|
| Requirement 1 | Install and maintain network security controls | Default-deny NetworkPolicies, CNI policy enforcement, ingress security, WAF and egress filtering. |
| Requirement 2 | Apply secure configurations to all system components | CIS Kubernetes Benchmark, Pod Security Standards (Restricted), Kyverno admission policies and kube-bench scanning. |
| Requirement 3 | Protect stored account data | HashiCorp Vault Transit, encryption at rest for etcd, encrypted persistent volumes and secure deletion procedures. |
| Requirement 4 | Protect cardholder data with strong cryptography during transmission over open public networks | TLS encryption, HTTPS ingress, secure service-to-service communication and mutual TLS through a service mesh. |
| Requirement 5 | Protect all systems and networks from malicious software | Container image vulnerability scanning, Falco runtime threat detection, trusted image registries and security monitoring. |
| Requirement 6 | Develop and maintain secure systems and software | Secure CI/CD pipelines, dependency scanning, image signing, SBOM generation, code reviews and admission control. |
| Requirement 7 | Restrict access to system components by business need-to-know | Kubernetes RBAC, least-privilege roles, namespace isolation and Vault access policies. |
| Requirement 8 | Identify users and authenticate access | Individual user identities, OIDC authentication, ServiceAccount identities, MFA for administrative access and access reviews. |
| Requirement 9 | Restrict physical access to cardholder data | Physical access controls at the hosting facility, restricted server-room access, facility monitoring and provider security evidence. |
| Requirement 10 | Log and monitor all access to system components | Kubernetes API audit logging, Falco runtime alerts, centralized logging, Prometheus monitoring and Grafana dashboards. |
| Requirement 11 | Test security of systems and networks regularly | CIS benchmark assessments, kube-bench, kube-hunter, vulnerability scanning, penetration testing and security validation. |
| Requirement 12 | Support information security with organizational policies and programs | Security policies, incident response procedures, access management procedures, developer onboarding and periodic security reviews. |

## 3. Controls Already Implemented

The following controls have been configured in our local Kubernetes learning cluster:

### 3.1 Namespace Isolation

Created 12 namespaces across three environments:

- Development: dev-payments, dev-risk, dev-customer, dev-platform
- Staging: staging-payments, staging-risk, staging-customer, staging-platform
- Production: prod-payments, prod-risk, prod-customer, prod-platform

Purpose:
Separate application workloads by environment and business domain.

Evidence:
- `k8s/namespaces/finserv-namespaces.yaml`

### 3.2 ResourceQuotas

Configured ResourceQuotas for all 12 namespaces.

Purpose:
Control the maximum CPU, memory and Pod consumption of each namespace.

Evidence:
- `k8s/resource-quotas/finserv-resource-quotas.yaml`

### 3.3 LimitRanges

Configured LimitRanges for all 12 namespaces.

Purpose:
Set default, minimum and maximum CPU and memory requests and limits for containers.

Evidence:
- `k8s/limit-ranges/finserv-limit-ranges.yaml`

## 4. Planned Security Controls

The following controls will be implemented during the remaining project stages:

| Security Area | Planned Implementation | Related PCI-DSS Requirements |
|---|---|---|
| Network Security | Default-deny and allow-list NetworkPolicies | 1 |
| Cluster Hardening | Pod Security Standards and Kyverno | 2 |
| Secrets Management | HashiCorp Vault and encryption controls | 3, 7 |
| Data Encryption | TLS and service-to-service mTLS | 3, 4 |
| Runtime Security | Falco rules and runtime monitoring | 5, 10, 11 |
| Secure CI/CD | Trivy scanning, image signing and SBOM | 5, 6, 11 |
| Access Management | RBAC, OIDC and MFA design | 7, 8 |
| Audit Logging | Kubernetes audit logs and centralized logging | 10 |
| Security Testing | kube-bench and vulnerability assessments | 11 |
| Governance | Security policies and incident response playbook | 12 |

## 5. Audit Evidence Checklist

The following evidence will be collected during the project.

- [x] Namespace YAML manifests
- [x] ResourceQuota YAML manifests
- [x] LimitRange YAML manifests
- [ ] NetworkPolicy YAML manifests and connectivity test results
- [ ] RBAC roles and access verification results
- [ ] Vault policies and secrets integration evidence
- [ ] TLS and encryption configuration
- [ ] Falco rules and runtime alert evidence
- [ ] Container vulnerability scan reports
- [ ] Image signing and verification results
- [ ] Kubernetes audit logging configuration
- [ ] Security assessment and validation reports
- [ ] Incident response playbook
- [ ] Security and access management policies

## 6. Compliance Limitations

Kubernetes controls support only parts of PCI-DSS compliance.

Some requirements depend on infrastructure providers, organizational procedures and the complete cardholder data environment.

For example:

- Physical security must be demonstrated by the hosting facility or cloud provider.
- MFA and user identity controls require appropriate identity-provider configuration.
- Encryption at rest requires verification of the actual storage and etcd configuration.
- Network security requires testing of the CNI implementation and actual traffic flows.
- Security testing requires documented test results and remediation evidence.

A successful Kubernetes deployment alone does not prove PCI-DSS compliance.

## 7. Conclusion

This compliance mapping connects FinServ Digital's Kubernetes security architecture to all 12 PCI-DSS v4.0 requirements.

The project follows a defence-in-depth approach using namespace isolation, resource controls, network security, RBAC, Vault, runtime monitoring and secure CI/CD.

The mapping will be updated as additional controls are implemented and tested. Audit evidence will be collected to demonstrate the effectiveness of each control.
