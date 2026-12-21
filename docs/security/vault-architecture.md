# FinServ Digital - HashiCorp Vault Architecture

## 1. Objective

HashiCorp Vault is used to securely store and provide sensitive application
credentials such as database usernames and passwords.

The application does not store database credentials directly in its
Docker image or Kubernetes Deployment configuration.

## 2. Architecture

The secret management flow:

1. Database credentials are stored in HashiCorp Vault.
2. Kubernetes authenticates the application using its ServiceAccount.
3. Vault verifies the ServiceAccount using Kubernetes authentication.
4. Vault checks the application's assigned policy.
5. Vault Agent retrieves the permitted secret.
6. Vault Agent writes the secret into a shared volume.
7. The application reads the secret from `/vault/secrets/`.

## 3. Components Used

| Component | Purpose |
|---|---|
| HashiCorp Vault | Stores application secrets |
| Kubernetes Auth | Authenticates application Pods |
| ServiceAccount | Provides application identity |
| Vault Policy | Controls secret access |
| Vault Agent Injector | Adds Vault Agent to application Pods |
| NetworkPolicy | Restricts network communication |

## 4. Secret Policy

Policy name: `dev-payments-policy`

The policy grants read-only access to:

`secret/data/dev-payments/database`

The application cannot write or delete this secret through the policy.

## 5. Application Integration

Namespace: `dev-payments`

ServiceAccount: `payment-api-sa`

Vault Role: `dev-payments-role`

The Payment API Deployment uses Vault Agent Injector annotations.

The injected Vault Agent retrieves the database credentials and
writes them into:

`/vault/secrets/db-creds`

## 6. Network Security

- Default-deny NetworkPolicies are enabled.
- Payments Pods are allowed to communicate with Vault on TCP port 8200.
- Vault ingress is restricted to the Payments namespace.
- DNS traffic is explicitly allowed.

## 7. Validation

The following checks were performed:

- Vault Pod is running.
- Kubernetes authentication was configured.
- Application ServiceAccount was bound to a Vault role.
- Vault policy was successfully created.
- Vault Agent sidecar injection was verified.
- Secret file was verified inside the application container.
- Username and password fields were verified without displaying the password.

## 8. Security Limitations

This implementation uses Vault development mode for local learning.

Development mode has the following limitations:

- In-memory storage.
- No high availability.
- No production TLS configuration.
- Development root token.
- Secrets are lost if the Vault server restarts.

A production deployment requires persistent encrypted storage,
TLS, high availability, secure token management, backups,
and controlled administrative access.

## 9. Security Outcome

The application retrieves credentials through Vault instead of
hardcoding them into its container image or Deployment configuration.

This demonstrates centralized secret management and
identity-based access control in Kubernetes.
