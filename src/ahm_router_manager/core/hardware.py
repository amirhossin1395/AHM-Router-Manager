"""Curated router hardware facts from manufacturer product pages. C-2026.

Unknown values are deliberately omitted. A hardware profile is not proof of
the user's exact regional SKU, hardware revision, or firmware compatibility.
"""
from __future__ import annotations

HARDWARE_PROFILES = {
    "rt-ax58u": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ASUS",
        "hardware_revision_note": "CPU differs by V1/V2; verify the label and revision.",
        "specs": {
            "wifi_class": "AX3000",
            "wifi_bands": ["2.4 GHz", "5 GHz"],
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 2402},
            "mimo": {"2.4GHz": "2x2", "5GHz": "2x2"},
            "antennas": "4 external",
            "cpu": "V1: 1.5 GHz tri-core; V2: 1.7 GHz quad-core",
            "ram_mb": 512,
            "flash_mb": 256,
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "usb": "1x USB 3.2 Gen 1",
        },
        "source_name": "ASUS RT-AX58U official technical specifications",
        "source_url": "https://www.asus.com/networking-iot-servers/wifi-routers/asus-wifi-routers/rt-ax58u/techspec/",
    },
    "rt-ax86u": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ASUS",
        "hardware_revision_note": "Do not confuse RT-AX86U with RT-AX86S; the S variant has different CPU/RAM.",
        "specs": {
            "wifi_class": "AX5700",
            "wifi_bands": ["2.4 GHz", "5 GHz"],
            "wifi_max_theoretical_mbps": {"2.4GHz": 861, "5GHz": 4804},
            "mimo": {"2.4GHz": "3x3", "5GHz": "4x4"},
            "antennas": "3 external + 1 internal PCB",
            "cpu": "1.8 GHz quad-core",
            "ram_mb": 1024,
            "flash_mb": 256,
            "ethernet": "1x Gigabit WAN, 4x Gigabit LAN, 1x configurable 2.5G/1G WAN/LAN",
            "usb": "2x USB 3.2 Gen 1",
        },
        "source_name": "ASUS RT-AX86 series official technical specifications",
        "source_url": "https://www.asus.com/networking-iot-servers/wifi-routers/asus-gaming-routers/rt-ax86u/techspec/",
    },
    "rt-ax88u": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ASUS",
        "specs": {
            "wifi_class": "AX6000",
            "wifi_bands": ["2.4 GHz", "5 GHz"],
            "wifi_max_theoretical_mbps": {"2.4GHz": 1148, "5GHz": 4804},
            "mimo": {"2.4GHz": "4x4", "5GHz": "4x4"},
            "antennas": "4 external",
            "cpu": "1.8 GHz quad-core",
            "ram_mb": 1024,
            "flash_mb": 256,
            "ethernet": "1x Gigabit WAN + 8x Gigabit LAN",
            "usb": "2x USB 3.1 Gen 1",
        },
        "source_name": "ASUS RT-AX88U official technical specifications",
        "source_url": "https://www.asus.com/networking-iot-servers/wifi-routers/asus-wifi-routers/rt-ax88u/techspec/",
    },
    "rb941-2nd": {
        "status": "manufacturer_specs_found",
        "manufacturer": "MikroTik",
        "specs": {
            "product_code": "RB941-2nD",
            "cpu": "Qualcomm Atheros QCA9533, 650 MHz, single core",
            "ram_mb": 32,
            "flash_mb": 16,
            "wifi_bands": ["2.4 GHz"],
            "wifi_standard": "802.11b/g/n (Wi-Fi 4)",
            "wifi_max_theoretical_mbps": {"2.4GHz": 300},
            "ethernet": "4x 10/100 Mbps Fast Ethernet",
            "routeros_license": "Level 4",
            "power": "5 V Micro-USB",
        },
        "source_name": "MikroTik hAP lite official product specifications",
        "source_url": "https://mikrotik.com/product/RB941-2nD",
    },
    "ax3000t": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Xiaomi",
        "specs": {
            "wifi_class": "AX3000",
            "wifi_bands": ["2.4 GHz", "5 GHz"],
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 2402},
            "mimo": {"2.4GHz": "2x2", "5GHz": "2x2"},
            "antennas": "4 high-gain antennas",
            "ethernet": "4x 10/100/1000 Mbps auto WAN/LAN ports",
            "wifi_security": ["WPA-PSK", "WPA2-PSK", "WPA3-SAE"],
            "management": ["Web", "Xiaomi Home app"],
        },
        "source_name": "Xiaomi Router AX3000T official specifications",
        "source_url": "https://www.mi.com/global/product/xiaomi-router-ax3000t/specs/",
    },
    "gl-mt6000": {
        "status": "manufacturer_specs_found",
        "manufacturer": "GL.iNet",
        "specs": {
            "wifi_standard": "IEEE 802.11a/b/g/n/ac/ax (Wi-Fi 6)",
            "wifi_max_theoretical_mbps": {"2.4GHz": 1148, "5GHz": 4804},
            "cpu": "MediaTek quad-core, 2.0 GHz",
            "ram_mb": 1024,
            "storage_mb": 8192,
            "ethernet": "2x 2.5GbE (WAN + configurable WAN/LAN), 4x Gigabit LAN",
            "usb": "1x USB 3.0",
            "power": "12 V / 4 A",
        },
        "source_name": "GL.iNet Flint 2 official specifications",
        "source_url": "https://www.gl-inet.com/en-de/products/gl-mt6000/",
    },
    "gl-axt1800": {
        "status": "manufacturer_specs_found",
        "manufacturer": "GL.iNet",
        "specs": {
            "wifi_standard": "IEEE 802.11a/b/g/n/ac/ax (Wi-Fi 6)",
            "wifi_max_theoretical_mbps": {"2.4GHz": 600, "5GHz": 1200},
            "cpu": "Qualcomm IPQ6000, 1.2 GHz quad-core",
            "ram_mb": 512,
            "storage_mb": 128,
            "ethernet": "1x WAN + 2x LAN, 10/100/1000 Mbps",
            "usb": "1x USB 3.0",
            "other": "MicroSD slot up to 512 GB",
        },
        "source_name": "GL.iNet Slate AX official specifications",
        "source_url": "https://www.gl-inet.com/en-gb/products/gl-axt1800/",
    },
    "mr70x": {
        "status": "manufacturer_specs_found",
        "manufacturer": "MERCUSYS",
        "specs": {
            "wifi_class": "AX1800",
            "wifi_bands": ["2.4 GHz", "5 GHz"],
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 1201},
            "wifi_standard": "802.11ax/ac/a/b/g/n",
            "max_channel_width_mhz": 80,
            "ethernet": "1x Gigabit WAN + 3x Gigabit LAN",
            "antennas": "2 external 5 GHz + 2 external 2.4 GHz",
            "wifi_security": ["WPA", "WPA2", "WPA3"],
        },
        "source_name": "MERCUSYS MR70X official product specifications",
        "source_url": "https://www.mercusys.com/en/product/wifi-router/mr70x/",
    },
    "unifi-dream-router": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Ubiquiti",
        "specs": {
            "product_code": "UDR",
            "ethernet": "1x GbE WAN + 5x GbE ports (2 PoE)",
            "ids_ips_throughput_gbps": 1,
            "managed_unifi_devices": "20+ (vendor stated)",
            "wifi": "Integrated Wi-Fi; exact radio specs should be read from current datasheet/revision",
            "security": ["Stateful firewall", "Layer 7 firewall", "IDS/IPS"],
        },
        "source_name": "Ubiquiti UniFi Dream Router official technical specifications",
        "source_url": "https://techspecs.ui.com/unifi/cloud-gateways/udr",
    },
    "edgerouter-x": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Ubiquiti",
        "specs": {
            "cpu": "Dual-core 880 MHz MIPS1004Kc",
            "ram_mb": 256,
            "storage_mb": 256,
            "ethernet": "5x 10/100/1000 RJ45 (PoE input/pass-through functions depend on port)",
            "power": "12 V DC adapter or 24 V passive PoE",
            "max_power_w": 5,
        },
        "source_name": "Ubiquiti EdgeRouter X official technical specifications",
        "source_url": "https://techspecs.ui.com/uisp/wired/er-x",
    },
    "mr7350": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Linksys",
        "specs": {
            "wifi_class": "AX1800",
            "wifi_standard": "Wi-Fi 6 (802.11ax)",
            "wifi_bands": ["2.4 GHz", "5 GHz"],
            "cpu": "1.2 GHz quad-core",
            "ram_mb": 512,
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "usb": "1x USB 3.0",
            "antennas": "2 internal/non-detachable adjustable antennas",
        },
        "source_name": "Linksys MR7350 official support specifications",
        "source_url": "https://support.linksys.com/kb/article/947-en/",
    },
}


def get_hardware_profile(model_id: str) -> dict:
    profile = HARDWARE_PROFILES.get(model_id)
    if profile is None:
        return {
            "model_id": model_id,
            "status": "not_researched",
            "manufacturer_specs_found": False,
            "hardware_verified": False,
            "specs": {},
            "source_name": None,
            "source_url": None,
            "note": "No verified manufacturer specification has been added to this catalog record yet.",
        }
    return {
        "model_id": model_id,
        **profile,
        "manufacturer_specs_found": True,
        "hardware_verified": False,
        "note": "Manufacturer-published model-level specifications; verify regional SKU, hardware revision and label on the actual device.",
    }


def all_hardware_profiles(model_ids: list[str]) -> list[dict]:
    return [get_hardware_profile(model_id) for model_id in model_ids]
