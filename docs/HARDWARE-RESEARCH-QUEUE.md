# Hardware Research Queue / صف پژوهش سخت‌افزار

**AHMDEV · C-2026**

The catalog currently contains 93 models:
- 79 profiles sourced from manufacturer-published documentation.
- 1 profile sourced from an official operator listing: Irancell FD-i40 B2. It is not counted as manufacturer-sourced.
- 13 catalog records remain `not_researched`.

A catalog record must not be promoted to researched status using a different model's datasheet, a reseller-only claim, or a guessed hardware revision. All profiles retain `hardware_verified: false`; published model specifications do not certify a particular physical unit or firmware.

## Remaining records / مدل‌های باقی‌مانده

| Model ID | Brand / model | Evidence still needed |
|---|---|---|
| `fd-i40-b1` | Irancell FD-i40 B1 | Operator/OEM datasheet tied specifically to B1; don't reuse B2 facts. |
| `tf-i60-h1` | Irancell TF-i60 H1 | Exact H1 hardware revision and official OEM/operator datasheet. |
| `ha4100-r` | MCI HA4100-R | Official MCI/OEM specification sheet for the exact suffix. |
| `ha4200` | MCI HA4200 | Exact SKU/revision documentation; reseller pages alone are insufficient. |
| `ha4400` | MCI HA4400 | Official model-level hardware sheet and band/port revision details. |
| `b315s-607` | Huawei B315s-607 | Huawei support identifies the SKU, but an accessible exact-SKU hardware specification document is still needed. |
| `mf253s` | ZTE MF253S | ZTE MF253 documentation does not automatically establish MF253S specifications. |
| `gt-b3800` | Samsung GT-B3800 | Samsung support/manual is available; extract exact radio and interface details from the official manual before adding a profile. |
| `sm-v100t` | Samsung SM-V100T | Exact Samsung/OEM technical documentation; do not rely solely on reseller listings. |
| `sm-v101f` | Samsung SM-V101F | Samsung support lists the manual, but exact hardware facts must be extracted from that manual. |
| `ax6000` | Xiaomi Router AX6000 | Exact AX6000 product documentation; do not substitute AX9000 or AX3000T data. |
| `vmg8825-t50` | Zyxel VMG8825-T50 | Exact model datasheet. The available VMG3625-T50B document is a different model and must not be reused. |
| `rt1900a` | Belkin RT1900A | Exact Belkin product documentation. Synology RT1900ac is a different brand/model and must not be used. |

## Acceptance checklist / معیار پذیرش
A new profile may be added only when:
1. The source is from the device manufacturer or the operator that publishes the exact branded model.
2. The model name and suffix match the catalog record exactly.
3. Hardware revision, regional SKU and firmware caveats are recorded.
4. Only facts explicitly present in the source are entered; unknown CPU/RAM/flash/bands/ports remain omitted.
5. The profile has a direct HTTPS source URL and keeps `hardware_verified: false`.
6. Catalog tests pass and the capability matrix / README counts are updated.

## Scope boundary
Hardware research is not protocol compatibility research. A documented CPU, Wi-Fi standard or port layout does not imply that AHM Router Manager can connect to or safely write settings on that model. Live adapter support remains protocol-scoped and unverified against physical devices.
