# Security Policy

## Supported use

Use AHM Router Manager only with routers and networks you own or are explicitly authorized to administer.

## Current release limitations

The initial dashboard has no user authentication and must not be exposed to the public internet. Keep it bound to localhost unless you understand and accept the risks of enabling LAN access. Do not configure router port forwarding for this application.

## Reporting a vulnerability

Do not publish passwords, session cookies, public IP addresses, or other secrets in an issue. Report security concerns privately to the repository maintainer through GitHub's private vulnerability reporting feature when available.

## Planned safeguards

Before configuration-changing router features are released, the project must add authentication, CSRF protection, strict target validation, safe credential storage, explicit user confirmation, rate limiting, and audit logging.
