# Model adapter architecture | معماری آداپتور مدل‌ها

## Current implementation status

- 93 model-specific adapter source files are stored under `devices/<brand>/<model>/adapter.py`.
- The registry dynamically loads all 93 catalog entries.
- The three Irancell model entries inherit their dedicated simulator adapter profile.
- The other 90 model entries remain catalog-only safe stubs.
- Four protocol-level, read-only drivers are now implemented separately: MikroTik RouterOS REST, OpenWrt ubus JSON-RPC, FRITZ!Box TR-064 discovery, and the official UniFi Network integration API.
- Protocol drivers are not automatically assigned to every model of a brand. They require a compatible firmware/controller, explicit local host, credentials or API key, and a user-authorized connection.
- No physical device has been tested by this project. All hardware compatibility remains unverified.

## Implemented protocol drivers

| Driver | Official interface | Implemented read operations |
|---|---|---|
| MikroTik | RouterOS REST | system resource, interfaces, IP addresses |
| OpenWrt | ubus JSON-RPC | system board/info, network interface dump |
| FRITZ!Box | TR-064 | device description and service discovery |
| UniFi | Official Network integration API | sites, devices, clients |

All drivers use private/local target validation, bounded timeouts, a 2 MB response cap, TLS verification by default (for HTTPS), and read-only methods. No write, reboot, reset, firmware flash, or configuration mutation methods are exposed.

## Important protocol constraints

- MikroTik REST requires RouterOS web access and a least-privilege user. HTTPS is strongly recommended; HTTP Basic credentials must never be sent over an untrusted network.
- OpenWrt requires the ubus HTTP JSON-RPC endpoint and an account/ACL that permits only the requested read methods.
- FRITZ!Box TR-064 services vary by model and FRITZ!OS version. This implementation only retrieves the device description and discovers services; it does not assume service/action availability.
- UniFi's official local integration API requires a supported UniFi Network version and API key. The controller API is not the same as a standalone consumer router interface.

## Adding verified model support

A model can move beyond catalog-only only after its exact hardware revision and firmware are recorded, vendor-supported management interfaces are documented, and authorized read-only tests pass. Never guess login routes, endpoints, credentials, or undocumented protocols. Add target allow-listing, authenticated session handling, CSRF defenses, secret redaction, audit logging, capability negotiation, timeouts, and tests before enabling writes.

## Registry API

- `GET /api/adapters`: list loaded model adapter metadata.
- `GET /api/adapter/<model-id>`: inspect one model adapter.
- `GET /api/catalog`: model and source-file locations.
- `GET /api/capabilities`: dashboard capability statuses.

The presence of a model folder or adapter file is not proof of device compatibility.
