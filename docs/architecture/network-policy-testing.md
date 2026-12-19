# FinServ Digital - Network Policy Testing

## Objective
Implement Zero Trust networking using Kubernetes
NetworkPolicies and Calico CNI.

## Default Security
- Applied default-deny ingress and egress policies
  to all 12 namespaces.
- Allowed DNS traffic to CoreDNS on UDP/TCP port 53.

## Approved Communication
- Payments to Risk in development.
- Source: dev-payments / payment-api
- Destination: dev-risk / risk-api
- Protocol: TCP
- Port: 80

## Blocked Communication
- Payments to Customer in development.
- No explicit allow policy exists.
- Connection timed out after 5 seconds.

## Test Results

| Test | Expected | Actual |
|------|----------|--------|
| Payments to Risk | Allowed | HTTP 200 OK |
| Payments to Customer | Blocked | Connection timeout |
| DNS resolution | Allowed | Successful |

## Security Outcome
Only explicitly approved communication is permitted.
All other traffic remains blocked by default.

## Scope and Limitations
Tests were performed using temporary Nginx Pods
in a local Kind cluster with Calico CNI.

These tests demonstrate NetworkPolicy enforcement.
They do not establish production PCI-DSS compliance.
