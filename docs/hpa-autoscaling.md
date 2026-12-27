# Horizontal Pod Autoscaling (HPA)

## Overview
Implemented Kubernetes Horizontal Pod Autoscaling (HPA) to automatically adjust the number of Payments API pods based on CPU utilization.

## Configuration
- Deployment: payments-api-v3
- Namespace: dev-payments
- Minimum replicas: 2
- Maximum replicas: 5
- Target CPU utilization: 70%
- Metrics Server: Installed and configured

## Resource Configuration
- CPU request: 50m
- CPU limit: 100m
- Memory request: 32Mi
- Memory limit: 64Mi

## Verification
Verified HPA using:

`kubectl get hpa -n dev-payments`

Observed CPU utilization: 2% / 70%.

Verified that both Payments API pods were running successfully.

## Benefits
- Automatically adjusts pod replicas based on CPU utilization.
- Helps handle changing application workloads.
- Improves resource utilization.
- Supports application availability through multiple replicas.

## Environment
Tested locally using Kubernetes Kind cluster.

Note: This is a local demonstration. Production scaling and performance require further load testing.

## Autoscaling Load Test Results

Performed a temporary CPU load test on the Payments API pods.

### Observations
- Initial state: 2 running replicas.
- CPU utilization increased to approximately 200%.
- HPA automatically increased the desired replica count from 2 to 5.
- ResourceQuota limited actual Payments API pods to 3 during the test.
- Temporary CPU load was stopped.
- CPU utilization returned to approximately 2%.
- HPA automatically scaled down to 2 replicas.
- Final deployment status: 2/2 pods ready.

### Result
Successfully demonstrated CPU-based horizontal autoscaling and recovery
using a local Kind Kubernetes cluster.

Note: The test demonstrates autoscaling behavior, not production
performance or capacity.
