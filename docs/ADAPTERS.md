# Model adapter architecture | معماری آداپتور مدل‌ها

## Current implementation status

- 93 model-specific adapter source files are stored under `devices/<brand>/<model>/adapter.py`.
- The registry dynamically loads all 93 catalog entries.
- The three Irancell model entries inherit their dedicated simulator adapter profile.
- The other 90 model entries remain catalog-only safe stubs.
- Four protocol-level read-only drivers are implemented: MikroTik RouterOS REST, OpenWrt ubus JSON-RPC, FRITZ!Box TR-064 discovery, and the official UniFi Network integration API.
- The local dashboard now exposes these drivers in a dedicated Live Protocol panel. Credentials are request-scoped and are not written to disk or retained by the server.
- No physical device has been tested by this project. A successful live read proves only that the selected endpoint answered; it does not certify every model or firmware revision.

## Live protocol panel

The `GET /api/protocols` endpoint lists supported read operations. The dashboard sends a same-origin JSON request to `POST /api/protocol/<driver>/read`. The endpoint accepts only an explicit allow-list of read operations, validates the local target, limits request size, and discards the adapter and credentials after the request.

Supported drivers and operations:

| Driver | Official interface | Read operations |
|---|---|---|
| MikroTik | RouterOS REST | system resource, interfaces, IP addresses |
| OpenWrt | ubus JSON-RPC | system board/info, network interface dump |
| FRITZ!Box | TR-064 | device description and service discovery |
| UniFi | Network integration API | sites, devices, clients |

## Important setup notes

- MikroTik REST is a full-featured interface capable of writes, but AHM exposes only GET-based read methods. Create a dedicated least-privilege RouterOS account with read/API/REST API permissions. Use HTTPS and a trusted router certificate.
- OpenWrt ubus requires the ubus HTTP JSON-RPC endpoint and ACLs that permit only the requested read methods. This driver currently uses HTTPS; configure a trusted HTTPS endpoint or a local TLS reverse proxy.
- FRITZ!Box discovery uses the local TR-064 device-description endpoint. The default local discovery port is 49000 over HTTP and this implementation sends no credentials. It does not invoke SOAP actions or change configuration.
- UniFi requires a supported UniFi Network application and an API key created for the local integration API. The Site ID is required for device/client queries.

## Safety boundaries

The service binds to loopback only. The live protocol route requires a same-origin browser request. Router targets must be private/local IP addresses or hostnames that resolve exclusively to private/local addresses. HTTP redirects are not followed. HTTPS certificate verification is enabled by default for HTTPS drivers. Never expose the local management server publicly, disable TLS verification on an untrusted network, or use an administrator account where a read-only account is supported.

Credentials are transient request data. They are not written to disk, displayed in results, or logged by AHM. Avoid saving them in browser autofill. A live response may itself contain sensitive network metadata; review it before sharing.

## Verification levels

- `catalog-only`: model is listed; no live hardware protocol is assigned.
- `protocol-implemented-unverified`: generic protocol code exists, but this project's model/firmware combination has not been physically validated.
- `verified`: reserved for a specific hardware revision and firmware tested by maintainers with documented results.

Never mark a device verified merely because its brand uses a supported protocol.

## API

- `GET /api/protocols`: read-only protocol list and allow-listed operations.
- `POST /api/protocol/<driver>/read`: one ephemeral live read request.
- `GET /api/adapters`: catalog adapter metadata.
- `GET /api/adapter/<model-id>`: inspect one model adapter.
- `GET /api/catalog`: model and source-file locations.
- `GET /api/capabilities`: dashboard capability statuses.
