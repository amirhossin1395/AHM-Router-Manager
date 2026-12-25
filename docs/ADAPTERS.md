# Model adapter architecture | معماری آداپتور مدل‌ها

## Current implementation status

- 93 model-specific adapter source files are stored under `devices/<brand>/<model>/adapter.py`.
- Four generic, protocol-level read-only drivers are implemented: MikroTik RouterOS REST, OpenWrt ubus JSON-RPC, FRITZ!Box TR-064 discovery, and the official UniFi Network integration API.
- A dedicated Live Protocol panel is integrated into the local dashboard. It supports explicit read operations only; no router configuration writes are exposed.
- No physical device has been certified by this project. A successful API response is not a hardware/firmware verification.

## Supported read operations

| Driver | Official interface | Read operations |
|---|---|---|
| MikroTik | RouterOS REST | system resource, interfaces, IP addresses |
| OpenWrt | ubus JSON-RPC | system board/info, network interface dump |
| FRITZ!Box | TR-064 | device description and service discovery |
| UniFi | Network integration API | sites, devices, clients |

## Setup notes

- MikroTik REST requires RouterOS v7, HTTPS and a dedicated least-privilege user with read/API/REST API policies.
- OpenWrt ubus requires the ubus HTTP JSON-RPC endpoint and ACLs for requested read methods. This driver currently uses HTTPS; configure a trusted HTTPS endpoint or local TLS reverse proxy.
- FRITZ!Box discovery uses the local TR-064 description endpoint on port 49000 over HTTP. No credentials or SOAP actions are sent.
- UniFi requires a supported UniFi Network application and an API key created for its local integration API. Site ID is required for device/client queries.

## Safety and verification

The service binds to loopback only. Live requests require a same-origin browser request, are limited to allow-listed read methods, and are restricted to private/local targets. HTTP redirects are not followed. HTTPS certificate verification is enabled by default for HTTPS drivers. Hostname checks resolve all returned addresses, but DNS can change between validation and connection; prefer a literal private IP for router targets.

Credentials are transient request data and are not written to disk or logged by AHM. Avoid browser autofill and use a least-privilege account. A live response may contain sensitive network metadata.

Verification levels:
- `catalog-only`: model is listed; no live hardware protocol is assigned.
- `protocol-implemented-unverified`: generic protocol code exists, but this project's model/firmware combination has not been physically validated.
- `verified`: reserved for a specific hardware revision and firmware tested by maintainers.

## API

- `GET /api/protocols`: read-only protocol list.
- `POST /api/protocol/<driver>/read`: one ephemeral live read request.
- `GET /api/adapters`, `GET /api/adapter/<model-id>`, `GET /api/catalog`, `GET /api/capabilities`.
