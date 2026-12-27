# Centralized Monitoring with Prometheus and Grafana

## Overview
Implemented centralized monitoring for the FinServ Kubernetes platform using Prometheus and Grafana.

## Tools Used
- Prometheus – Collects Kubernetes metrics.
- Grafana – Visualizes metrics through dashboards and graphs.
- Node Exporter – Collects node-level metrics.
- Kube State Metrics – Monitors Kubernetes resource states.
- Helm – Deploys the monitoring stack.

## Implementation
1. Added the Prometheus Community Helm repository.
2. Installed kube-prometheus-stack in the monitoring namespace.
3. Configured Prometheus with 3-day metric retention.
4. Configured Grafana with resource limits suitable for a local Kind cluster.
5. Connected Grafana to Prometheus.
6. Verified live metrics using the PromQL query `up`.

## Verification
- Prometheus pod running successfully.
- Grafana pod running successfully.
- Prometheus data source connected successfully.
- Metrics displayed in Grafana Explore.

## Access
Grafana was accessed locally using Kubernetes port forwarding:

`kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80`

URL: http://localhost:3000

## Note
This is a local Kubernetes demonstration environment using Kind. It is intended for learning and testing, not production-scale performance validation.
