# Falco Runtime Security Monitoring

## Overview
Falco is an open-source runtime security tool used to detect
suspicious activity inside Kubernetes containers.

## Installation
- Installed Falco using Helm.
- Used the modern eBPF driver.
- Deployed Falco in the `falco` namespace.

## Verification
- Verified Falco DaemonSet was running.
- Confirmed syscall event monitoring was enabled.
- Tested shell activity inside the payment-api container.

## Detection Result
Falco successfully detected a shell process running
inside the payment-api container.

Alert details:
- Event: Shell spawned in a container
- Process: sh
- Container: payment-api
- Namespace: dev-payments

## Security Benefit
Falco helps detect suspicious runtime activity inside
containers and provides alerts for security monitoring.

## Note
This is a local Kubernetes demonstration using Kind.
