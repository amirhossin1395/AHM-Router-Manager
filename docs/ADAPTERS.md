# AHM Router Manager — Adapter and security reference | راهنمای آداپتورها و امنیت

**AHMDEV · C-2026**

## Implementation status | وضعیت پیاده‌سازی

- 31 brands / 93 catalogued models.
- 93 model-specific adapter entry files. Most are catalog profiles, not live device drivers.
- Simulator coverage is separate from physical-device support.
- Four protocol-level read-only integrations are implemented: MikroTik RouterOS REST, OpenWrt ubus JSON-RPC, FRITZ!Box TR-064 discovery, and UniFi Network integration API.
- No physical router model/firmware combination is certified by this project.

## Read-only protocol coverage | پوشش پروتکل‌های فقط‌خواندنی

| Protocol | Read operations | Requirements |
|---|---|---|
| MikroTik RouterOS REST | system resource, interfaces, IP addresses | RouterOS v7, HTTPS, least-privilege read/API account |
| OpenWrt ubus | board, system info, interface dump | ubus JSON-RPC endpoint, HTTPS or trusted local TLS proxy, read ACL |
| FRITZ!Box TR-064 | device description, service discovery | local TR-064 enabled, port 49000; no SOAP action is invoked |
| UniFi Network API | sites, devices, clients | supported Network application, local integration API key, site ID for devices/clients |

These are protocol integrations, not blanket support for every device from those vendors. Firmware, hardware revision, enabled services, permissions, endpoint paths, and vendor API versions affect compatibility.

## Run locally | اجرا

```bash
python run.py
```

The service binds to loopback only (default `127.0.0.1:8080`). It is not a network-wide router service. Keep it on a trusted computer and do not expose it through port forwarding, a public tunnel, or a reverse proxy.

## Live read workflow | اتصال زنده

1. Open the dashboard on the same computer that can reach the router.
2. Select the matching protocol; do not choose a vendor based only on its brand.
3. Enter a private/local router address and the documented port.
4. Use a dedicated least-privilege account or API key. Never use a cloud account or share credentials.
5. Keep TLS certificate verification enabled. A self-signed certificate should be installed/trusted locally rather than bypassing verification on an untrusted network.
6. Run one read operation and review returned metadata before sharing it.

Credentials are transient request values. AHM does not persist them in its own database or log request bodies. The browser may offer its own autofill; do not save router secrets on shared devices.

## Security controls | کنترل‌های امنیتی

- Loopback-only bind; non-loopback bind values are rejected.
- POST endpoints require a matching loopback Origin and Host.
- JSON content type, single Content-Length, no Transfer-Encoding, strict request-size limits, and JSON-object validation.
- Protocol and operation allow-lists; no configuration-write methods are exposed.
- Local/private target validation, bounded timeouts and response size, no automatic redirects, and TLS verification by default.
- Security headers on API and static responses; no-store for API responses.
- Model identifiers and UniFi site identifiers are validated before use.

DNS hostnames are resolved and checked before a connection, but ordinary hostname resolution can change between validation and connection (DNS rebinding / TOCTOU). For the strongest target assurance, enter the router's literal private IP address. Do not use this app to probe arbitrary hosts.

## API | رابط برنامه‌نویسی

- `GET /api/health`
- `GET /api/protocols`
- `POST /api/protocol/<driver>/read` — allow-listed read operation only
- `GET /api/adapters`, `GET /api/adapter/<model-id>`
- `GET /api/catalog`, `GET /api/capabilities`, `GET /api/models`
- `GET /api/state/<model-id>`
- `POST /api/action/<model-id>` — simulator only; does not control hardware

All live protocol calls are ephemeral and read-only. Simulator actions must never be interpreted as physical router operations.

## Verification levels | سطح تأیید

- `catalog-only`: model is listed; no model-specific live driver is assigned.
- `protocol-implemented-unverified`: generic protocol code exists, but this project's exact hardware revision and firmware have not been tested.
- `verified`: only after repeatable physical testing on a named hardware revision and firmware, with documented results.

Never mark a device verified because another device from the same vendor uses the same protocol.

## Roadmap | نقشه راه

1. Add protocol conformance tests using sanitized fixtures from vendor documentation.
2. Add optional local integration tests against dedicated lab devices.
3. Implement model/firmware capability negotiation and per-device compatibility reports.
4. Add credential redaction and structured audit events without secret values.
5. Only after independent review, design any configuration-write feature with explicit user confirmation, rollback and backups.

**AHMDEV · C-2026**


## Configuration writes — limited and explicit | نوشتن تنظیمات — محدود و شفاف

The first live write implementation is RouterOS-only and currently supports:
- Set system identity (router name).
- Set DNS resolver addresses (1–4 IPv4/IPv6 addresses).

Each operation reads the previous state, sends one documented RouterOS REST command, then reads the state again. The API requires an explicit confirmation flag and verified HTTPS. It does not expose arbitrary RouterOS console commands or generic URL/path writes.

OpenWrt, FRITZ!Box and UniFi remain read-only in this release. Their write paths require separate vendor-specific implementation, ACL/service discovery, per-firmware capability checks and rollback behavior. The dashboard must not report a write as successful for those protocols. Wi-Fi, LAN, DHCP, firewall, NAT, VPN, QoS, mesh, cellular and reboot controls remain simulator-only unless a future driver explicitly advertises and implements that exact capability.

Never use a full administrator account for routine dashboard writes. Create a dedicated RouterOS user with only the required read/write/API/REST API policies, restrict it to the local management host, and keep HTTPS certificate verification enabled.


## Live capability endpoint | endpoint وضعیت قابلیت‌های واقعی

`GET /api/live-capabilities` returns the explicit live-write allow-list and per-domain status. It distinguishes:
- `partial`: only named, implemented operations are live (currently RouterOS identity and DNS).
- `simulator_only`: UI simulation only; no physical-router write is sent.
- `not_implemented`: no live implementation is available.

The endpoint deliberately reports `hardware_verified: false` and `model_firmware_verified: false`. It is a protocol-level status report, not a promise that a given router model or firmware supports an operation. The UI and future clients should use this endpoint to avoid presenting unavailable controls as live.

`GET /api/health` reports `simulator+limited-live-writes`; `GET /api/protocols` now separates read operations from allow-listed write operations.
