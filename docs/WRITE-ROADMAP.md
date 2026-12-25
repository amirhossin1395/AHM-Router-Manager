# Live Configuration Management Roadmap / نقشه راه مدیریت واقعی تنظیمات

**AHMDEV · C-2026**

## Product objective / هدف محصول

AHM Router Manager is a local-first, multi-vendor control plane. It may change a physical router only through a documented, authenticated, vendor-specific interface, and only for operations explicitly listed as available for that protocol. A catalog entry or protocol implementation is not proof that a particular hardware revision or firmware is compatible.

هدف AHM Router Manager ایجاد یک پنل محلی و یکپارچه برای مدیریت روترهای چندبرندی است. تغییر دستگاه واقعی فقط از طریق رابط مستند و احراز هویت‌شده همان سازنده و فقط برای عملیات صریحاً پشتیبانی‌شده مجاز است. وجود مدل در کاتالوگ یا پیاده‌سازی یک پروتکل، تأیید سازگاری سخت‌افزار و Firmware مشخص نیست.

## Implemented live write scope / دامنه عملیات نوشتن زنده

### MikroTik RouterOS REST

The current protocol allow-list contains:
- `set_identity` — change router identity.
- `set_dns` — change DNS servers.
- `add_port_forward` — add a narrowly defined NAT port-forward.
- `add_firewall_block` — add an IPv4 forward-chain source-IP block for LAN-to-WAN traffic.
- `add_simple_queue` — add a simple queue.
- `add_dhcp_reservation` — add a static DHCP lease.
- `add_wireguard_peer` — add a peer to an existing WireGuard interface.

Creation operations use fixed, reviewed REST paths and typed payloads. Plans are bound to the exact target and normalized payload; commit re-reads state and verifies the created resource. Important limits: a port-forward exposes an internal service to the internet; the firewall block is narrowly scoped and IPv4-only; DHCP reservations are not automatically conflict-probed; simple queues may be bypassed by FastTrack; adding a WireGuard peer does not configure interface addresses, routes, firewall rules or a client profile.

### OpenWrt ubus / rpcd UCI

The current protocol allow-list contains:
- `set_wifi` — update SSID and passphrase on an existing `wifi-iface` section.
- `set_dhcp_range` — update the existing `lan` DHCP section's pool and lease time.
- `add_firewall_block` — add a named IPv4 LAN-to-WAN source-IP reject rule.
- `add_port_forward` — add a named WAN-to-LAN IPv4 redirect.
- `add_dhcp_reservation` — add a named static DHCP host reservation.

The write flow reads existing UCI state, validates the requested section and values, stages a narrow change, uses rollback-enabled `uci apply` with a 90-second window, reads the configuration back, and confirms only after verification. Wi-Fi passphrases are masked in previews and audit output. Firewall and NAT writes require existing `lan` and `wan` zones. A port-forward creates internet exposure and must be used only when the target service is intentionally public. Runtime behavior still depends on the installed OpenWrt/rpcd version and configuration.

### Read-only integrations

- FRITZ!Box TR-064: service discovery and read operations only; no write operations.
- UniFi Network API: site/device/client reads only; no write operations.

The dashboard exposes only operations allowed by the selected protocol. The legacy direct `/write` route remains disabled.

## Safety requirements / الزامات ایمنی

1. Never translate simulator state directly into a physical-device command. Each adapter must map typed user intent to documented vendor-specific operations.
2. Never accept arbitrary shell commands, URLs, UCI package names, SOAP actions, or REST paths from browser input.
3. Every write must use a server-generated, short-lived, single-use plan token bound to the protocol, target, operation and exact normalized payload.
4. Commit must re-read the relevant state and reject stale plans before device I/O.
5. Preview must show the exact intended change and meaningful risks. Commit requires a separate explicit confirmation.
6. Re-read the changed resource after applying. An HTTP success response alone is not proof of effective configuration.
7. Do not claim rollback unless the adapter invokes a documented rollback mechanism and verifies its behavior. OpenWrt's current UCI apply flow uses a 90-second rollback window; this is not a guarantee of physical recovery from every device or firmware fault.
8. Never persist credentials, passwords, API keys, session identifiers or plan tokens in browser storage, logs, audit records or error messages.
9. Keep the local server loopback-only, enforce TLS certificate verification for writes, reject redirects and public-network targets, and retain request size, origin and input validation.
10. A protocol implementation is not hardware certification. A model/firmware combination remains `unknown` until repeatable tests on that exact combination pass.

## Capability domains / حوزه‌های قابلیت

| Domain | Current live status | Important limits |
|---|---|---|
| Identity | Partial — MikroTik | Router identity only |
| DNS | Partial — MikroTik | DNS server setting only |
| Wi-Fi | Partial — OpenWrt | Existing WPA-protected Wi-Fi section; SSID/passphrase only |
| DHCP | Partial — MikroTik + OpenWrt | Static reservation on MikroTik; pool and static host on OpenWrt |
| Firewall | Partial — MikroTik + OpenWrt | Narrow client-to-WAN IPv4 block only |
| NAT / port forwarding | Partial — MikroTik + OpenWrt | Add a specific forward only |
| QoS | Partial — MikroTik | Simple queue only; FastTrack caveat |
| VPN | Partial — MikroTik | Add peer to an existing WireGuard interface only |
| LAN, WAN, guest Wi-Fi, IPv6, cellular APN | Simulator only | No physical-device write |
| Client access, parental controls, mesh | Simulator only | No physical-device write |
| Backup/restore, firmware update, reboot/factory reset | Not implemented | No live action |

Unsupported domains must remain unavailable for physical devices. A simulator control must never be presented as a live router operation.

## Vendor implementation roadmap / نقشه توسعه سازندگان

### MikroTik RouterOS REST
- Discover RouterOS version, installed wireless package, menu schema and object IDs before exposing additional settings.
- Next candidates: Wi-Fi configuration using the correct API family (`/interface/wireless` versus `/interface/wifi`), then carefully scoped LAN/DHCP, firewall/NAT extensions and system actions.
- Do not assume one wireless path or schema applies to every RouterOS release or device.

### OpenWrt ubus / rpcd UCI
- Next candidates: broader Wi-Fi controls, interface/LAN settings and DNS, only after version/package discovery and per-option validation.
- Keep package, section-type and option allow-lists explicit. Treat `network`, `wireless`, `dhcp` and `firewall` as separate configuration domains.
- Verify effective network state after UCI apply; warn when changing management connectivity could disconnect the session.

### FRITZ!Box TR-064
- Discover service descriptions and SCPD action schemas at runtime.
- Add writes only for documented actions actually exposed by the detected device and firmware, over authenticated HTTPS.
- Do not scrape undocumented web UI endpoints.

### UniFi Network API
- Add writes only against the documented API version exposed by the actual Network application/controller.
- Read the resource before update, preserve required fields, validate the response, and GET the resource again.
- Do not assume cloud Site Manager and local Network application APIs have identical capabilities.

## Validation and release gates / معیارهای اعتبارسنجی

Every new live operation must include:
- positive unit tests with sanitized fixtures;
- negative tests for malformed values, unsupported sections, conflicts and unauthorized targets;
- stale-plan, single-use-token, read-back failure and secret-redaction tests;
- updated capability documentation and UI gating;
- passing CI;
- physical validation on an exact model and firmware before that combination can be marked verified.

No physical router has been certified by the current project status. Do not use production credentials or run write tests against a household router until a safe test device, backup and recovery path are available.

## Current status / وضعیت فعلی

| Protocol | Live read | Live write |
|---|---|---|
| MikroTik RouterOS REST | Implemented; hardware unverified | Seven allow-listed operations listed above |
| OpenWrt ubus | Implemented; hardware unverified | Five allow-listed operations listed above |
| FRITZ!Box TR-064 | Discovery/read only | Not implemented |
| UniFi Network API | Read-only | Not implemented |

The 93 catalog records are not 93 certified devices. The project target is broad management coverage through tested, vendor-specific capabilities—not fabricated universal support.
