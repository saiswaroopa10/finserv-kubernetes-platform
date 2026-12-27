# Container Image Signing and Verification using Cosign

## Overview
Cosign is used to sign and verify container images to ensure
image authenticity and integrity.

## Tools Used
- Docker
- Local Docker Registry
- Cosign 2.6.2

## Implementation
1. Created a local Docker registry on port 5003.
2. Tagged and pushed finserv-payments-api:v3.
3. Generated Cosign public and private keys.
4. Signed the container image using the private key.
5. Verified the image signature using the public key.

## Verification Result
Cosign successfully verified the image signature.

Image:
localhost:5003/finserv-payments-api:v3

Verification:
- Signature validation successful.
- Image digest matched.
- Public key verification successful.

## Security Benefit
Image signing helps ensure that container images
are authentic and have not been tampered with.

## Note
This implementation uses a local Docker registry
and a local Kubernetes development environment.
