# Live Configuration Management Roadmap / نقشه راه مدیریت واقعی تنظیمات

**AHMDEV · C-2026**

## Product objective / هدف محصول

AHM Router Manager is intended to manage every configuration category that a selected physical router actually exposes through a documented, authenticated management interface. The UI is a unified control plane; it is not a promise that every vendor, model, hardware revision, or firmware exposes every setting.

هدف AHM Router Manager مدیریت همه دسته‌های تنظیماتی است که دستگاه فیزیکی انتخاب‌شده واقعاً از طریق رابط مدیریتی مستند و احراز هویت‌شده ارائه می‌کند. پنل یکپارچه است، اما این به معنی وجود همه قابلیت‌ها در تمام برندها و مدل‌ها نیست.

## Implemented live write scope / دامنه نوشتن زنده پیاده‌سازی‌شده

- MikroTik RouterOS REST: `set_identity`, `set_dns`, `add_port_forward`, `add_firewall_block`, `add_simple_queue`, `add_dhcp_reservation`, and `add_wireguard_peer`. The creation operations use fixed REST paths and typed allow-listed payloads; the commit re-reads matching rules/leases and verifies the new record.
- OpenWrt ubus UCI: `set_wifi` on an existing `wifi-iface` section, `set_dhcp_range` on the existing `lan` DHCP section, plus `add_firewall_block`, `add_port_forward`, and `add_dhcp_reservation` using named UCI sections. UCI changes use `apply` with a 90-second rollback window and are confirmed only after the configuration is read back. Wi-Fi passphrases are masked in previews and audit logs.
- The write UI exposes only operations for the selected protocol. The direct legacy `/write` route remains disabled.
- These are protocol implementations, not hardware certification. No physical router has been tested. Firewall support is limited to adding an IPv4 forward-chain rule that blocks one client from WAN, placed before the detected FastTrack rule. WireGuard support adds a peer only to an existing interface; it does not provision interface addresses, routes, firewall rules or a client profile. FRITZ!Box and UniFi writes, general firewall policy editing, generic LAN/other VPN/mesh/firmware actions remain unimplemented.

## Non-negotiable behavior / اصول قطعی

1. A capability is enabled only after protocol, model identity, firmware, API/service availability, and permissions are checked.
2. Never send a generic simulator payload directly to a router. Each vendor adapter maps typed intent to documented vendor-specific operations.
3. No arbitrary command, arbitrary URL, arbitrary UCI package, shell, or SOAP action from browser input.
4. Every write has a server-generated, short-lived, single-use plan token bound to the target, protocol, operation, and exact normalized payload. The commit endpoint re-reads current state and rejects stale plans.
5. The preview shows exact before/after fields and any likely service interruption. User confirmation is separate from preview.
6. Backup/rollback is advertised only where the device API provides a documented mechanism and the adapter can verify it. Otherwise the UI must say rollback is unavailable and request an explicit risk acknowledgement for irreversible operations.
7. After applying, re-read the changed fields. A successful HTTP response alone is not proof that the requested state is active.
8. Credentials and secrets are never persisted in logs, audit records, browser storage, or error messages. Secrets are write-only where the vendor API requires it.
9. Keep the local server loopback-only. Keep TLS certificate verification enabled for writes. Reject redirects and public-network targets.
10. A protocol implementation is not model certification. A model/firmware combination remains `unknown` until repeatable physical tests pass.

## Capability domains / حوزه‌های قابلیت

| Domain | Example operations | Risk / interruption |
|---|---|---|
| Identity & system | router name, time zone, LED, reboot | reboot disconnects |
| Wi-Fi | SSID, passphrase, security, band, channel, guest WLAN, WPS | Wi-Fi clients disconnect |
| LAN | LAN address, subnet, VLAN | management session may be lost |
| DHCP | server enable, pool, lease, reservations | clients may need renew |
| WAN / cellular | connection mode, APN, roaming, WAN profile | Internet outage |
| DNS / IPv6 | resolver, DoH/DoT, IPv6 mode/prefix | DNS/session interruption |
| Clients | client label, block/unblock, access schedule | device loses access |
| Firewall / NAT | rules, UPnP, DMZ, port forwarding, MAC filters | lockout/exposure risk |
| QoS | queue policy, shaping, limits | performance changes |
| VPN | client/server profile, routes, peers | tunnel interruption; keys are sensitive |
| Parental controls | schedules, domain/category policy | access restrictions |
| Mesh / radio | mesh role, radio settings, steering | coverage interruption |
| Backup / restore | export, import, restore point | restore may overwrite all settings |
| Firmware / reset | upgrade, factory reset | high impact; separate protected workflow |

Unsupported domains must be disabled per device, not simulated as real operations.

## Vendor implementation tracks / مسیرهای سازندگان

### MikroTik RouterOS REST
- Current live writes: system identity, DNS, port-forward creation, simple-queue creation and DHCP static reservations.
- Next: Wi-Fi configuration using the correct RouterOS wireless package/API family (legacy `/interface/wireless` versus `/interface/wifi`), then LAN/DHCP, address lists/firewall/NAT, queues, VPN and system actions.
- Discover RouterOS version, installed wireless package, menu schema and object IDs before exposing a setting. Use the RouterOS CLI reference for the detected version; do not assume one Wi-Fi path works on all devices.
- Prefer REST PATCH/PUT/DELETE for resource operations. Restrict POST to fixed, reviewed command paths.

### OpenWrt ubus / rpcd UCI
- Current live writes: none.
- Use authenticated ubus `uci` methods (`get`, `set`, `add`, `delete`, `commit`, and supported `apply`) with package/section/option allow-lists.
- Read current UCI state first, stage a narrowly scoped delta, validate it, use rpcd's rollback-capable apply workflow only when the detected rpcd supports it, then verify the effective network state.
- Wi-Fi, network, DHCP, firewall and system settings are separate packages and may vary by OpenWrt release and installed packages.

### FRITZ!Box TR-064
- Current live writes: none.
- Discover service descriptions and SCPD action schemas at runtime. Invoke only discovered, allow-listed SOAP actions over HTTPS with FRITZ!Box credentials.
- First target: WLANConfiguration actions such as `SetSSID`, `SetConfig`, `SetSecurityKeys`, `SetChannel`, and `SetEnable`, only if the service and action are present.
- Do not scrape undocumented web UI endpoints. TR-064 services/actions vary by model and FRITZ!OS version.

### UniFi Network API
- Current live writes: none.
- First targets: documented Wi-Fi Broadcast create/update/delete and network update endpoints, using the controller's actual API version and site/resource IDs.
- Read the resource before update, preserve required fields, validate response, then GET the resource again. Use API keys with minimum required permissions.
- Do not assume the cloud Site Manager API and local Network application API expose identical write capabilities.

## Implemented in current main / پیاده‌سازی‌شده در شاخه اصلی

- RouterOS identity and DNS writes now use a server-side 90-second single-use preview token. The token binds driver, target, port, operation and normalized payload; it is consumed before device I/O.
- Commit re-reads the exact pre-change state and rejects stale previews. The UI shows before/after values and asks for a separate confirmation.
- After write, the adapter reads the changed setting back. A bounded metadata-only audit endpoint is available at `GET /api/audit`; secrets and tokens are excluded.
- The legacy direct `/write` route is disabled.
- Scope remains only the two existing MikroTik writes. No Wi-Fi/LAN/DHCP/firewall/NAT/VPN/QoS writes were added by this safety-core change.

## Implemented in main / پیاده‌سازی‌شده در شاخه اصلی

- RouterOS identity and DNS writes use a server-side 90-second, single-use preview token.
- The token is bound to the exact protocol, target host, port, operation and normalized payload; it is consumed before device I/O.
- Commit re-reads the pre-change value and rejects stale previews. The UI shows before/after and asks for separate confirmation.
- After applying, the adapter reads the setting back. `GET /api/audit` returns bounded metadata-only events; secrets and tokens are excluded.
- The legacy direct write endpoint is disabled.
- This safety flow currently protects only the two existing MikroTik writes. It does not imply Wi-Fi, LAN, DHCP, firewall, NAT, VPN or QoS writes exist.

## Completed live write scope / دامنه نوشتن زنده تکمیل‌شده

- MikroTik RouterOS REST: identity and DNS writes, guarded by one-time preview/commit.
- OpenWrt ubus UCI: update an existing `wifi-iface` SSID/passphrase and the existing `lan` DHCP range. Changes use `uci apply` with rollback enabled for 90 seconds; the server confirms only after read-back matches.
- OpenWrt Wi-Fi passphrases are masked in previews and audit logs. Only the exact existing UCI section types are accepted.
- No physical router has been tested. LAN IP, firewall, NAT, VPN, QoS, WAN, and other features remain unimplemented for live writes.

## Delivery sequence / ترتیب تحویل

1. **Write safety core:** capability discovery, operation schemas, plan/preview/commit lifecycle, one-time confirmation token, stale-state detection, audit redaction, and tests.
2. **Wi-Fi across supported adapters:** SSID, password, security, enable/disable, channel/band only when each adapter reports support. Verify after apply and warn about client disconnection.
3. **LAN and DHCP:** address/pool/reservations with target reachability checks and recovery guidance.
4. **WAN, DNS, IPv6 and cellular:** validate provider-specific fields and warn about loss of connectivity.
5. **Firewall, NAT, client controls and parental controls:** prevent accidental management lockout and public exposure.
6. **QoS, VPN, mesh, automation and monitoring:** expose only real API capabilities; secrets remain write-only.
7. **Backup/restore, reboot, firmware and factory reset:** separate high-risk workflows with explicit extra confirmation and tested recovery paths.

Each delivery must include adapter unit tests with sanitized fixtures, negative tests, documentation, and CI. Physical testing on an exact router model and firmware is required before marking that combination `verified`.

## Current status / وضعیت فعلی

| Protocol | Live read | Live write |
|---|---|---|
| MikroTik RouterOS REST | implemented, hardware unverified | identity + DNS only |
| OpenWrt ubus | implemented, hardware unverified | not implemented |
| FRITZ!Box TR-064 | discovery/read only | not implemented |
| UniFi Network API | implemented, hardware unverified | not implemented |

The UI simulator is not a physical router adapter. The 93 catalog entries are not 93 certified devices. The target is broad management coverage through vendor-specific capabilities, not fabricated universal support.
