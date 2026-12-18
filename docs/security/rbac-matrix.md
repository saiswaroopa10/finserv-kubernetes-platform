# FinServ Digital - RBAC Permission Matrix

## Purpose
This document defines access permissions for six platform personas.
The goal is to follow the principle of least privilege.

## RBAC Personas

| Persona | Access Scope | Main Permissions |
|---|---|---|
| Platform Administrator | Entire cluster | Full administrative access |
| Namespace Administrator | Assigned namespace | Manage applications and namespace resources |
| Developer | Own team namespace | View Pods, Services, Deployments and logs |
| CI/CD Service Account | Approved namespaces | Deploy and update applications |
| Security Auditor | All namespaces | Read-only security and compliance access |
| Monitoring Service Account | All namespaces | Read Pod status and metrics |

## Security Restrictions

- Developers cannot create or modify Secrets.
- Developers can exec into development and staging Pods only.
- Developers cannot exec into production Pods.
- CI/CD pipelines cannot read Secrets directly.
- Development CI/CD cannot access staging or production.
- Security Auditors cannot modify resources.
- Monitoring accounts cannot read Secrets or ConfigMaps.
- Platform Administrator access must be restricted to authorised people and protected with MFA and break-glass procedures.

## Implemented RBAC Resources

- Developer Role and RoleBinding in dev-payments.
- Developer Role and RoleBinding in staging-payments.
- Namespace Administrator Role and RoleBinding in dev-payments.
- CI/CD Role and RoleBinding in dev-payments.
- Security Auditor ClusterRole and ClusterRoleBinding.
- Monitoring ClusterRole and ClusterRoleBinding.
- Platform Administrator ClusterRoleBinding using cluster-admin.

## Permission Verification

Permission tests were performed using:

kubectl auth can-i

Verified permissions include:

- Developer can view Pods and logs.
- Developer can exec into development and staging Pods.
- Developer cannot exec into production Pods.
- Developer cannot read Secrets.
- Namespace Administrator can manage resources in its assigned namespace.
- CI/CD can deploy applications but cannot read Secrets.
- Security Auditor has read-only access.
- Monitoring ServiceAccount can access Pod metrics but not Secrets or ConfigMaps.
- Platform Administrator has cluster-wide administrative access.

## Environment Scope

- Development: dev-payments, dev-risk, dev-customer, dev-platform
- Staging: staging-payments, staging-risk, staging-customer, staging-platform
- Production: prod-payments, prod-risk, prod-customer, prod-platform

## Production Security Note

The Platform Administrator ClusterRoleBinding uses the built-in cluster-admin role for this local learning exercise. In a real production environment, human administrators should authenticate through an approved identity provider with MFA, and privileged access should be tightly controlled.
