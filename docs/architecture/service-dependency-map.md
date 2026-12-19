
# FinServ Digital - Microservice Dependency Map

## 1. Payments Domain
1. payment-api
2. payment-processor
3. transaction-service
4. payment-gateway
5. refund-service

## 2. Risk Domain
6. risk-api
7. fraud-detection
8. credit-scoring
9. risk-engine
10. transaction-monitor

## 3. Customer Domain
11. customer-api
12. customer-profile
13. authentication-service
14. notification-service
15. customer-support

## 4. Platform Domain
16. api-gateway
17. service-discovery
18. audit-service
19. logging-service
20. configuration-service

## 5. Communication Principles

- External users communicate through the API Gateway.
- The API Gateway communicates with approved application services.
- Payments services communicate with required Risk services.
- Customer services communicate with approved authentication and notification services.
- All domains send security events to the Audit Service.
- Services should not communicate with unrelated services.
- All namespaces follow default-deny network access.

## 6. Security Objective

Apply Zero-Trust Network Security.

Only explicitly approved communication is allowed.
All other network traffic must be denied.
