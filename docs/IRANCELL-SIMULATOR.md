# Irancell simulator milestone

## Model profiles
- `fd-i40-b1` — Irancell FD-i40 B1
- `fd-i40-b2` — Irancell FD-i40 B2
- `tf-i60-h1` — Irancell TF-i60 H1

These are independent model identities sharing a simulator contract. They do not imply that the models share a physical firmware API.

## Simulator controls
Wi-Fi and guest network; LAN/DHCP; WAN/APN/network mode/roaming/DNS; client listing and block toggles; firewall settings; parental domain list; port-forwarding CRUD; simulated SMS read state; system preferences; simulated reboot/reset; event log.

## API contract
State is returned by `GET /api/state/{model-id}`. Actions are sent as JSON to `POST /api/action/{model-id}`:

```json
{"action":"wifi.update","payload":{"ssid":"MyNetwork","enabled":true}}
```

Supported action names: `wifi.update`, `lan.update`, `wan.update`, `firewall.update`, `parental.update`, `system.update`, `client.block`, `client.rename`, `port.add`, `port.delete`, `sms.read`, `device.reboot`, `device.reset`, `logs.clear`.

Every response for a successful action includes `simulated: true`. State is in-memory and is reset on application restart.

## Not implemented as real hardware operations
Device discovery, authentication against modem firmware, live signal/SIM/traffic collection, SMS transmission/deletion, actual Wi-Fi/LAN/WAN configuration, firewall enforcement, port mapping, reboot and factory reset. These must not be presented as working physical-device controls until a documented adapter exists and is verified for the exact firmware.
