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
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 1201},
            "spatial_streams": "2x2",
            "cpu": "1.2 GHz quad-core",
            "ram_mb": 512,
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "usb": "1x USB 3.0",
            "antennas": "2 internal/non-detachable adjustable antennas",
        },
        "source_name": "Linksys MR7350 official support specifications",
        "source_url": "https://support.linksys.com/kb/article/947-en/",
    },
    "nighthawk-mr6550": {
        "status": "manufacturer_specs_found", "manufacturer": "NETGEAR",
        "hardware_revision_note": "Radio bands and carrier support vary by regional SKU; verify the exact suffix.",
        "specs": {
            "product_code": "MR6550 (M6 Pro)",
            "cellular_modem": "Qualcomm Snapdragon X65 5G Modem-RF System",
            "cellular": "5G Sub-6 + mmWave; 4G LTE Category 20 (regional SKU dependent)",
            "wifi": "Dual-band Wi-Fi 6E AXE3600",
            "ethernet": "1x 2.5Gbps Ethernet",
            "battery_mah": 5040, "display": "2.8-inch touchscreen",
            "external_antenna_ports": "2x TS-9",
        },
        "source_name": "NETGEAR Nighthawk M6 Pro official product specifications",
        "source_url": "https://www.netgear.com/mobile-wifi/hotspots/mr6550/",
    },
    "rt6600ax": {
        "status": "manufacturer_specs_found", "manufacturer": "Synology",
        "specs": {
            "cpu": "1.8 GHz quad-core", "ram_mb": 1024,
            "wifi_standard": "Wi-Fi 6, simultaneous tri-band",
            "wifi_max_theoretical_mbps": {"5GHz_1": 4800, "5GHz_2": 1200, "2.4GHz": 600},
            "ethernet": "1x 2.5GbE + 3x Gigabit LAN; Gigabit WAN + 2.5GbE dual-WAN port",
            "usb": "1x USB 3.2 Gen 1",
        },
        "source_name": "Synology RT6600ax official hardware specifications",
        "source_url": "https://www.synology.com/en-us/products/RT6600ax?tab=spec",
    },
    "wrx560": {
        "status": "manufacturer_specs_found", "manufacturer": "Synology",
        "specs": {
            "cpu": "1.4 GHz quad-core", "ram_mb": 512, "ram_type": "DDR4",
            "wifi_standard": "Wi-Fi 6, simultaneous dual-band",
            "wifi_max_theoretical_mbps": {"2.4GHz": 600, "5GHz": 2400},
            "ethernet": "1x 2.5GbE + 3x Gigabit LAN; Gigabit WAN + 2.5GbE dual-WAN port",
            "usb": "1x USB 3.2 Gen 1",
        },
        "source_name": "Synology WRX560 official hardware specifications",
        "source_url": "https://www.synology.com/en-us/products/WRX560",
    },
    "rt2600ac": {
        "status": "manufacturer_specs_found", "manufacturer": "Synology",
        "specs": {
            "cpu": "1.7 GHz dual-core", "ram_mb": 512, "ram_type": "DDR3",
            "wifi_standard": "Wi-Fi 5 (802.11ac), dual-band",
            "ethernet": "4x Gigabit LAN + 1x Gigabit WAN; dual-WAN capability",
            "usb": "1x USB 3.0 + 1x USB 2.0", "sd_card": "SDXC/SDHC card reader",
        },
        "source_name": "Synology official router comparison specifications",
        "source_url": "https://www.synology.com/en-us/products/compare/routers",
    },
    "hopper-kn-3811": {
        "status": "manufacturer_specs_found", "manufacturer": "Keenetic",
        "specs": {
            "product_code": "KN-3811", "cpu": "MediaTek MT7981B, 1.3 GHz dual-core",
            "ram_mb": 512, "ram_type": "DDR4", "flash_mb": 256,
            "wifi_class": "AX3000", "wifi_bands": ["2.4 GHz", "5 GHz"],
            "antennas": "2.4 GHz: 2 external; 5 GHz: 3 external",
            "ethernet": "4x 1 Gbps", "usb": "1x USB 3.0",
        },
        "source_name": "Keenetic Hopper KN-3811 official specifications",
        "source_url": "https://keenetic.com/en/keenetic-hopper",
    },
    "hero-4g-plus-kn-2311": {
        "status": "manufacturer_specs_found", "manufacturer": "Keenetic",
        "specs": {
            "product_code": "KN-2311", "cpu": "MediaTek MT7621A, 880 MHz dual-core",
            "ram_mb": 256, "ram_type": "DDR3", "flash_mb": 128,
            "wifi_class": "AX1800", "wifi_bands": ["2.4 GHz", "5 GHz"],
            "ethernet": "4x 1 Gbps", "usb": "1x USB 3.0",
            "cellular_modem": "ASR1826 LTE modem", "cellular_max": "LTE Category 6, up to 300 Mbps",
            "sim": "nano-SIM", "cellular_bands": "FDD-LTE B1/B3/B5/B7/B8/B20; TDD-LTE B38/B40/B41",
        },
        "source_name": "Keenetic Hero 4G+ KN-2311 official specifications",
        "source_url": "https://keenetic.com/en/keenetic-hero-4g-plus-kn-2311",
    },
    "vigor-2865": {
        "status": "manufacturer_specs_found", "manufacturer": "DrayTek",
        "hardware_revision_note": "2865, 2865ac, 2865ax and LTE/VoIP suffix variants differ; confirm exact suffix.",
        "specs": {
            "dsl": "VDSL2 35b / VDSL2 / ADSL2+",
            "ethernet": "1x Gigabit WAN/LAN switchable + 5x Gigabit LAN",
            "usb": "2x USB 2.0 for supported peripherals/modems",
            "nat_throughput": "Up to 950 Mbps Ethernet WAN with hardware acceleration",
            "vpn": "IPsec; model/firmware-specific throughput",
            "multi_wan": "Ethernet WAN plus DSL and supported USB cellular modem options",
        },
        "source_name": "DrayTek Vigor 2865 official product specifications",
        "source_url": "https://www.draytek.co.uk/products/business/vigor-2865",
    },
    "vigor-2927": {
        "status": "manufacturer_specs_found", "manufacturer": "DrayTek",
        "hardware_revision_note": "2927, 2927ac, 2927L and other suffix variants differ; verify the exact SKU.",
        "specs": {
            "ethernet": "1x Gigabit WAN + 1x switchable Gigabit WAN/LAN + 5x Gigabit LAN",
            "usb": "2x USB 2.0 on standard model; variant dependent",
            "nat_throughput": "Up to 950 Mbps single WAN; up to 1.8 Gbps aggregate dual WAN with hardware acceleration",
            "vpn": "IPsec and SSL VPN; throughput depends on firmware/model",
            "multi_wan": "Dual Ethernet WAN; supported USB cellular modem WAN options",
        },
        "source_name": "DrayTek Vigor 2927 official technical specifications",
        "source_url": "https://www.draytek.ie/products/business/vigor-2927",
    },
    "vigor-2765": {
        "status": "manufacturer_specs_found", "manufacturer": "DrayTek",
        "hardware_revision_note": "2765, 2765ac, 2765ax and VoIP suffix variants differ; verify exact SKU.",
        "specs": {
            "dsl": "VDSL2 35b / VDSL2 / ADSL2+",
            "ethernet": "1x Gigabit WAN/LAN switchable + 4x Gigabit LAN (one LAN port is used as WAN when switched)",
            "usb": "USB 2.0 for supported 3G/4G modem; additional USB functions vary by variant",
            "nat_throughput": "Up to 950 Mbps Ethernet WAN with hardware acceleration",
            "vpn": "IPsec; up to 150 Mbps stated for series",
        },
        "source_name": "DrayTek Vigor 2765 official technical specifications",
        "source_url": "https://www.draytek.co.uk/products/soho/vigor-2765",
    },
    "fritzbox-7590-ax": {
        "status": "manufacturer_specs_found", "manufacturer": "AVM",
        "specs": {
            "dsl": "Integrated ADSL2+ / VDSL2 supervectoring modem up to 300 Mbps",
            "wifi_standard": "Wi-Fi 6 (802.11ax)",
            "wifi_max_theoretical_mbps": {"5GHz": 2400, "2.4GHz": 1200},
            "mimo": "4x4",
            "ethernet": "Gigabit Ethernet ports; consult exact hardware version for port roles",
            "security": ["WPA2", "WPA3"], "mesh": True,
            "vpn": ["WireGuard", "IPsec"],
        },
        "source_name": "AVM FRITZ!Box 7590 AX official product specifications",
        "source_url": "https://fritz.com/en/products/fritz-box-7590-ax-20002998",
    },
    "fastmile-5g-gateway-3-2": {
        "status": "manufacturer_specs_found", "manufacturer": "Nokia",
        "specs": {
            "cellular": "5G fixed wireless access; NSA and SA carrier aggregation",
            "wifi_standard": "Wi-Fi 6 (802.11ax), dual-band 4+4 connectivity",
            "antennas": "Omnidirectional antenna, 7.6 dBi",
            "optional_hardware": ["External antenna connections", "RJ-11 VoIP/VoLTE", "GPS", "eSIM", "Bluetooth", "3-axis accelerometer"],
        },
        "source_name": "Nokia FastMile 5G Gateway 3.2 official product information",
        "source_url": "https://onestore.nokia.com/asset/212728",
    },
    "tl-mr6400": {
        "status": "manufacturer_specs_found", "manufacturer": "TP-Link",
        "hardware_revision_note": "Specifications vary by hardware version and regional LTE bands; check the version printed on the label.",
        "specs": {
            "product_code": "TL-MR6400",
            "cellular": "4G LTE Category 4; up to 150 Mbps downlink / 50 Mbps uplink",
            "cellular_bands": "FDD-LTE B1/B3/B5/B7/B8/B20/B28; TDD-LTE B38/B40/B41 (regional version dependent)",
            "wifi_standard": "Wi-Fi 4 (802.11b/g/n), 2.4 GHz",
            "wifi_max_theoretical_mbps": {"2.4GHz": 300},
            "ethernet": "3x 10/100 LAN + 1x 10/100 LAN/WAN",
            "sim": "Nano-SIM or Micro-SIM depending on hardware revision",
            "antennas": "2 detachable external LTE antennas",
        },
        "source_name": "TP-Link TL-MR6400 official specifications",
        "source_url": "https://www.tp-link.com/nordic/home-networking/5g-4g-router/tl-mr6400/",
    },
    "mr80x": {
        "status": "manufacturer_specs_found", "manufacturer": "MERCUSYS",
        "specs": {
            "wifi_class": "AX3000",
            "wifi_standard": "Wi-Fi 6 (802.11ax), dual-band",
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 2402},
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "antennas": "4x 5 dBi fixed omnidirectional antennas",
            "security": "WPA-PSK / WPA2-PSK / WPA3-SAE",
        },
        "source_name": "MERCUSYS MR80X official specifications",
        "source_url": "https://www.mercusys.com/en/product/wifi-router/mr80x/",
    },
    "rax50": {
        "status": "manufacturer_specs_found", "manufacturer": "NETGEAR",
        "hardware_revision_note": "Regional and hardware revisions can vary; confirm exact RAX50 SKU.",
        "specs": {
            "wifi_class": "AX5400",
            "wifi_standard": "Wi-Fi 6 dual-band, 6-stream",
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 4800},
            "cpu": "1.5 GHz triple-core",
            "ram_mb": 512, "flash_mb": 256,
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "usb": "1x USB 3.0",
            "antennas": "4 external",
        },
        "source_name": "NETGEAR RAX50 official datasheet",
        "source_url": "https://www.downloads.netgear.com/files/GDC/RAX50/RAX50.pdf",
    },
    "mx4200": {
        "status": "manufacturer_specs_found", "manufacturer": "Linksys",
        "hardware_revision_note": "MX4200 v1 and v2 have different physical dimensions; confirm revision. CPU/RAM figures are not included because the cited support page does not publish them.",
        "specs": {
            "wifi_standard": "Wi-Fi 6 (802.11ax), tri-band mesh",
            "spatial_streams": 8,
            "ethernet": "1x Gigabit Internet WAN + 4x Gigabit Ethernet ports",
            "usb": "1x USB 3.0",
            "mesh": "Linksys Intelligent Mesh",
            "channel_widths_mhz": [20, 40, 80],
        },
        "source_name": "Linksys MX4200 official support specifications",
        "source_url": "https://support.linksys.com/kb/article/952-en/",
    },
    "udm-se": {
        "status": "manufacturer_specs_found", "manufacturer": "Ubiquiti",
        "specs": {
            "cpu": "Quad-core ARM Cortex-A57, 1.7 GHz",
            "ram_mb": 4096, "ram_type": "DDR4",
            "flash_mb": 16384, "flash_type": "eMMC",
            "ssd_gb": 128,
            "ethernet": "8x 1GbE LAN + 1x 2.5GbE RJ45 WAN",
            "sfp": "2x 10G SFP+",
            "poe": "6x PoE + 2x PoE+",
            "ids_ips_throughput": "3.5 Gbps",
        },
        "source_name": "Ubiquiti UniFi Dream Machine Special Edition official technical specifications",
        "source_url": "https://techspecs.ui.com/unifi/cloud-gateways/udm-se",
    },
    "archer-mr600": {
        "status": "manufacturer_specs_found", "manufacturer": "TP-Link",
        "hardware_revision_note": "LTE bands and hardware details vary by regional SKU and hardware revision; this profile follows the EU V5 datasheet.",
        "specs": {
            "product_code": "Archer MR600 (EU V5)",
            "cellular": "4G+ LTE Category 6; up to 300 Mbps downlink / 50 Mbps uplink",
            "cellular_bands": "FDD-LTE B1/B3/B5/B7/B8/B20/B28; TDD-LTE B38/B40/B41",
            "wifi_standard": "Wi-Fi 5 (802.11ac), dual-band",
            "wifi_max_theoretical_mbps": {"2.4GHz": 300, "5GHz": 867},
            "ethernet": "1x Gigabit LAN/WAN + 3x Gigabit LAN",
            "sim": "Micro-SIM",
            "antennas": "2 detachable external LTE antennas",
        },
        "source_name": "TP-Link Archer MR600 EU V5 official datasheet",
        "source_url": "https://static.tp-link.com/upload/product-overview/2024/202406/20240618/Archer%20MR600%28EU%295.0_datasheet.pdf",
    },
    "gl-mt3000": {
        "status": "manufacturer_specs_found", "manufacturer": "GL.iNet",
        "specs": {
            "cpu": "MediaTek MT7981B dual-core, 1.3 GHz",
            "ram_mb": 512, "ram_type": "DDR4",
            "flash_mb": 256, "flash_type": "NAND",
            "wifi_standard": "Wi-Fi 6 (802.11ax), dual-band",
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 2402},
            "ethernet": "1x 2.5GbE WAN + 1x Gigabit LAN",
            "usb": "1x USB 3.0",
            "antennas": "2 retractable external Wi-Fi antennas",
        },
        "source_name": "GL.iNet Beryl AX GL-MT3000 official specifications",
        "source_url": "https://www.gl-inet.com/products/gl-mt3000/",
    },
    "mr7500": {
        "status": "manufacturer_specs_found", "manufacturer": "Linksys",
        "specs": {
            "wifi_class": "AXE6600",
            "wifi_standard": "Wi-Fi 6E, tri-band (2.4 / 5 / 6 GHz)",
            "spatial_streams": "2x2x4",
            "cpu": "1.8 GHz quad-core",
            "ram_mb": 2048, "ram_type": "DDR3L SDRAM",
            "ethernet": "1x 5Gbps WAN + 4x Gigabit LAN",
            "usb": "1x USB 3.0",
            "antennas": "1 internal + 4 external adjustable antennas",
        },
        "source_name": "Linksys MR7500 official support specifications",
        "source_url": "https://support.linksys.com/kb/article/8033-kr/",
    },
    "dwr-953": {
        "status": "manufacturer_specs_found",
        "manufacturer": "D-Link",
        "hardware_revision_note": "These specifications are for DWR-953 B1. A1/A2 and regional variants differ; check the device label.",
        "specs": {
            "product_code": "DWR-953 B1",
            "cellular": "LTE Cat 4; up to 150 Mbps downlink and 50 Mbps uplink",
            "wifi_standard": "802.11ac (Wi-Fi 5), simultaneous dual-band",
            "wifi_max_theoretical_mbps": {"2.4GHz": 300, "5GHz": 867},
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "cpu": "Realtek RTL8685PB, 1 GHz",
            "ram_mb": 128,
            "flash_mb": 16,
            "cellular_modem": "BroadMobi BM806U-E1"
        },
        "source_name": "D-Link DWR-953 B1 official product page and hardware manual",
        "source_url": "https://ftp.dlink.ru/pub/Router/DWR-953/Description/DWR-953_B1_User_Manual_v.4.0.1_18.01.23_EN.pdf"
    },
    "mf286c": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ZTE",
        "hardware_revision_note": "Regional/carrier variants may differ; verify the exact label and operator firmware.",
        "specs": {
            "product_code": "MF286C",
            "cellular": "LTE Advanced; up to 300 Mbps download using carrier aggregation",
            "wifi_standard": "802.11ac (Wi-Fi 5), dual-band",
            "wifi_max_theoretical_mbps": {"5GHz": 867},
            "mimo": "2x2 Wi-Fi MIMO",
            "ethernet": "4x Gigabit Ethernet",
            "usb": "1x USB 2.0",
            "sim": "Mini-SIM",
            "other": "Telephone port and two external LTE antenna connectors"
        },
        "source_name": "ZTE corporate announcement for MF286C/MF286R family",
        "source_url": "https://companies.mybroadband.co.za/zte/2021/03/24/zte-lte-router-mf286-series-support-irdetos-trusted-home-solution/"
    },

    "n6": {
        "status": "manufacturer_specs_found",
        "manufacturer": "NETIS",
        "specs": {
            "wifi_class": "AX1800",
            "wifi_standard": "Wi-Fi 6 (802.11ax), dual-band",
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 1201},
            "spatial_streams": "4 total streams",
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "usb": "1x USB 3.0 (optional by regional package)",
            "wifi_security": ["WPA", "WPA2", "WPA3"],
            "other": "EasyMesh support; device QoS; DHCP reservations"
        },
        "source_name": "NETIS N6 official product specifications",
        "source_url": "https://www.netis-systems.com/products/N6.html"
    },
    "wxr-6000ax12s": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Buffalo",
        "specs": {
            "wifi_standard": "Wi-Fi 6 (IEEE 802.11ax), dual-band",
            "wifi_max_theoretical_mbps": {"2.4GHz": 1147, "5GHz": 4803},
            "spatial_streams": {"2.4GHz": "4x4", "5GHz": "8 streams (80MHz 8x8 / 160MHz 4x4)"},
            "ethernet": "1x 10GbE WAN + 1x 10GbE LAN + 3x Gigabit LAN",
            "usb": "1x USB 3.2 Gen 1",
            "other": "Advanced QoS, EasyMesh, SPI and packet filtering"
        },
        "source_name": "Buffalo WXR-6000AX12S official product specifications",
        "source_url": "https://www.buffalo.jp/product/detail/wxr-6000ax12s.html"
    },
    "nr5103e": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Zyxel",
        "hardware_revision_note": "NR5103E is distinct from NR5103EV2; verify exact model suffix and operator firmware.",
        "specs": {
            "cellular": "5G NR 3GPP Release 15, NSA/SA, up to 4.67 Gbps downlink and 2.5 Gbps uplink (theoretical)",
            "cellular_spectrum": "Sub-6 GHz NR 2CC, up to 200 MHz channel bandwidth",
            "wifi_standard": "Wi-Fi 6 (802.11ax), 2x2 + 2x2",
            "mesh": "EasyMesh R2",
            "management": "Web GUI and TR-069 remote management"
        },
        "source_name": "Zyxel official 5G NR/4G LTE CPE quick sales guide",
        "source_url": "https://www.zyxel.com/service-provider/sites/default/files/2024-02/qsg_5g_nr_4g_lte_cpe_emea_240202_a4.pdf"
    },


    "archer-mr200": {
        "status": "manufacturer_specs_found",
        "manufacturer": "TP-Link",
        "hardware_revision_note": "Specifications below are for Archer MR200 EU V7.20; other hardware revisions and regional SKUs may differ.",
        "specs": {
            "cellular": "4G LTE Cat 4, up to 150 Mbps downlink and 50 Mbps uplink",
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac/n)",
            "wifi_max_theoretical_mbps": {"2.4GHz": 300, "5GHz": 433},
            "ethernet": "3x 10/100 LAN + 1x 10/100 LAN/WAN",
            "sim": "Nano SIM",
            "antennas": "2 detachable external LTE antennas",
            "other": "12V/1A power supply"
        },
        "source_name": "TP-Link Archer MR200 V7.20 official datasheet",
        "source_url": "https://www.tp-link.com/ae/document/126640/"
    },
    "dwr-920": {
        "status": "manufacturer_specs_found",
        "manufacturer": "D-Link",
        "hardware_revision_note": "DWR-920 Revision A1 datasheet; frequency bands and interfaces vary by region/revision.",
        "specs": {
            "cellular": "LTE Cat 4, up to 150 Mbps downlink and 50 Mbps uplink",
            "wifi_standard": "Wi-Fi 4 (802.11b/g/n), 2.4 GHz",
            "wifi_max_theoretical_mbps": {"2.4GHz": 300},
            "ethernet": "2x Gigabit Ethernet; one configurable WAN/LAN",
            "sim": "Standard Mini-SIM/UICC",
            "antennas": "2 detachable 3G/4G antennas",
            "security": ["WPA", "WPA2", "SPI firewall", "NAT"]
        },
        "source_name": "D-Link DWR-920 Revision A1 official datasheet",
        "source_url": "https://www.dlink.com/en/-/media/consumer_products/dwr/dwr-920/datasheet/dwr_920_datasheet_eu_en.pdf"
    },
    "rb2011uias": {
        "status": "manufacturer_specs_found",
        "manufacturer": "MikroTik",
        "hardware_revision_note": "Profile is based on RB2011UiAS-IN (without the 2HnD wireless suffix). Do not apply these radio specs to RB2011UiAS-2HnD variants.",
        "specs": {
            "cpu": "Qualcomm Atheros AR9344, single core, 600 MHz",
            "ram_mb": 128,
            "flash_mb": 128,
            "storage_type": "NAND",
            "ethernet": "5x 10/100 + 5x Gigabit Ethernet",
            "sfp": "1x SFP cage",
            "usb": "1x USB Type-A",
            "poe": "Passive PoE-in; passive PoE-out on Ether10 (variant-dependent)"
        },
        "source_name": "MikroTik RB2011UiAS-IN official product specifications",
        "source_url": "https://mikrotik.com/product/RB2011UiAS-IN"
    },
    "mc801a": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ZTE",
        "hardware_revision_note": "MC801A regional/operator variants differ. ZTE's published feature brief is not a guarantee of every carrier firmware's band support.",
        "specs": {
            "cellular": "5G NR NSA/SA and 4G compatibility; published peak 5G data rate up to 5.36 Gbps under EN-DC conditions",
            "wifi_standard": "Wi-Fi 6 (802.11ax)",
            "mimo": "4x4 cellular MIMO (manufacturer product announcement)",
            "ethernet": "Dual Gigabit Ethernet ports",
            "max_wifi_clients": 128,
            "other": "Smart ANT antenna selection"
        },
        "source_name": "ZTE official MC801A product announcement and specifications",
        "source_url": "https://www.zte.com.cn/global/about/news/20200709e2.html"
    },
    "rx9-pro": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Tenda",
        "hardware_revision_note": "Specifications are from the official RX9 Pro product datasheet; region and firmware may affect feature availability.",
        "specs": {
            "wifi_class": "AX3000",
            "wifi_standard": "Dual-band Wi-Fi 6 (802.11ax)",
            "wifi_max_theoretical_mbps": {"2.4GHz": 574, "5GHz": 2402},
            "ethernet": "1x Gigabit WAN + 3x Gigabit LAN",
            "antennas": "4x external 6 dBi antennas",
            "wifi_security": ["WPA-PSK", "WPA2-PSK", "WPA3-SAE/WPA2-PSK"],
            "other": "DHCP server, bandwidth control, virtual server/port forwarding, IPv6"
        },
        "source_name": "Tenda RX9 Pro official product datasheet",
        "source_url": "https://www.tendacn.com/prod/api/download/500024"
    },
    "rv160": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Cisco",
        "hardware_revision_note": "Wired RV160 only; do not merge RV160W wireless specifications. Cisco announced end-of-sale in 2021.",
        "specs": {
            "cpu": "Dual-core processor (exact model/frequency not specified in datasheet)",
            "ethernet_wan": "1x RJ-45/SFP Gigabit Ethernet combo WAN",
            "ethernet_lan": "4x RJ-45 Gigabit Ethernet",
            "console": "1x RJ-45 console",
            "firewall": "SPI firewall, DoS prevention, IP ACL",
            "vpn": ["IPsec", "PPTP", "OpenVPN server"],
            "qos": "4 queues; 802.1p, DSCP and WAN application-based priority",
            "nat_throughput_mbps": 600
        },
        "source_name": "Cisco RV160 official data sheet",
        "source_url": "https://www.cisco.com/c/en/us/products/collateral/routers/rv160-vpn-router/datasheet-c78-741410.html"
    },

    "wifi-beacon-g6": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Nokia",
        "hardware_revision_note": "Nokia WiFi Beacon 6; ISP-supplied variants and firmware can differ.",
        "specs": {
            "wifi_class": "AX4200",
            "wifi_standard": "Tri-band Wi-Fi 6 (802.11ax)",
            "mimo": {"2.4GHz":"2x2","5.2GHz":"2x2","5.8GHz":"4x4"},
            "ethernet": "1x Gigabit WAN + 2x Gigabit LAN",
            "mesh": "Nokia WiFi mesh; up to 6 units in one network",
            "coverage": "Up to 185 m² per unit (manufacturer claim)"
        },
        "source_name": "Nokia WiFi Beacon 6 official specifications",
        "source_url": "https://www.nokia.com/broadband-access/in-home-connectivity/home-wi-fi/wi-fi-beacon-6/"
    },
    "orbi-rbk752": {
        "status": "manufacturer_specs_found",
        "manufacturer": "NETGEAR",
        "hardware_revision_note": "RBK752 is a kit containing RBR750 router and RBS750 satellite; specifications describe both units.",
        "specs": {
            "wifi_class": "AX4200",
            "wifi_standard": "Tri-band Wi-Fi 6 (802.11ax)",
            "wifi_max_theoretical_mbps": {"2.4GHz":600,"5GHz_primary":1200,"5GHz_backhaul":2400},
            "cpu": "Quad-core 1.4 GHz (router and satellite)",
            "ram_mb": 1024,
            "flash_mb": 512,
            "ethernet": "Router: 1x Gigabit WAN + 3x Gigabit LAN; satellite: 2x Gigabit LAN",
            "mesh": "Dedicated tri-band wireless backhaul"
        },
        "source_name": "NETGEAR Orbi RBK752 official datasheet",
        "source_url": "https://www.downloads.netgear.com/files/GDC/RBK752/RBK752_DS.pdf"
    },

    "rv340": {
        "status": "manufacturer_specs_found", "manufacturer": "Cisco",
        "hardware_revision_note": "RV340 wired model; do not apply RV340W Wi-Fi specifications.",
        "specs": {
            "cpu": "Dual-core ARM, 900 MHz",
            "ram_mb": 1024, "flash_mb": 256,
            "ethernet": "2x Gigabit WAN + 4x Gigabit LAN",
            "usb": "2x USB (USB 3.0 and USB 2.0)",
            "firewall": "Stateful packet inspection",
            "vpn": ["IPsec", "PPTP", "Cisco SSL VPN/AnyConnect"]
        },
        "source_name": "Cisco RV340/RV345 official data sheet",
        "source_url": "https://www.cisco.com/c/en/us/products/collateral/routers/small-business-rv-series-routers/datasheet-c78-742350.html"
    },
    "rv345": {
        "status": "manufacturer_specs_found", "manufacturer": "Cisco",
        "hardware_revision_note": "RV345 wired 16-port model; RV345P has PoE and is a distinct variant.",
        "specs": {
            "cpu": "Dual-core ARM, 900 MHz",
            "ram_mb": 1024, "flash_mb": 256,
            "ethernet": "2x Gigabit WAN + 16x Gigabit LAN",
            "usb": "2x USB (USB 3.0 and USB 2.0)",
            "firewall": "Stateful packet inspection",
            "vpn": ["IPsec", "PPTP", "Cisco SSL VPN/AnyConnect"]
        },
        "source_name": "Cisco RV340/RV345 official data sheet",
        "source_url": "https://www.cisco.com/c/en/us/products/collateral/routers/small-business-rv-series-routers/datasheet-c78-742350.html"
    },
    "fritzbox-6690-cable": {
        "status": "manufacturer_specs_found", "manufacturer": "AVM",
        "hardware_revision_note": "Cable DOCSIS model; regional cable-provider provisioning may affect service availability.",
        "specs": {
            "cable": "DOCSIS 3.1, backward compatible with EuroDOCSIS 3.0",
            "wifi_standard": "Wi-Fi 6 (802.11ax), tri-band",
            "wifi_max_theoretical_mbps": {"2.4GHz": 1200, "5GHz": 4800},
            "mimo": "4x4",
            "ethernet": "1x 2.5GbE LAN + 3x Gigabit LAN",
            "usb": "2x USB 3.0",
            "security": ["WPA3/WPA2", "Firewall", "NAT"],
            "vpn": ["WireGuard", "IPsec"]
        },
        "source_name": "AVM FRITZ!Box 6690 Cable official technical specifications",
        "source_url": "https://fritz.com/en/products/fritz-box-6690-cable-20002965"
    },
    "eero-pro-6e": {
        "status": "manufacturer_specs_found", "manufacturer": "eero",
        "hardware_revision_note": "Cloud-managed eero gateway/extender; management and feature availability depend on eero account and service.",
        "specs": {
            "wifi_standard": "Wi-Fi 6E (802.11ax), tri-band",
            "mimo": "2x2 on 2.4 GHz, 5 GHz and 6 GHz",
            "wifi_channel_width_mhz": [20, 40, 80, 160],
            "ethernet": "1x 2.5GbE + 1x Gigabit Ethernet, auto-sensing WAN/LAN",
            "cpu": "1 GHz dual-core",
            "ram_mb": 1024,
            "flash_mb": 4096,
            "security": ["WPA2", "WPA3 (eero Labs feature)", "TLS 1.2+"]
        },
        "source_name": "eero Pro 6E official technical specifications",
        "source_url": "https://www.eero.com/shop/eero-pro-6e"
    },
    "eero-max-7": {
        "status": "manufacturer_specs_found", "manufacturer": "eero",
        "hardware_revision_note": "Cloud-managed mesh gateway/extender; specifications are vendor-stated maximums.",
        "specs": {
            "wifi_standard": "Wi-Fi 7 (802.11be), tri-band",
            "mimo": "2x2 at 2.4 GHz; 4x4 at 5 GHz and 6 GHz",
            "wifi_channel_width_mhz": [20, 40, 80, 160, 240, 320],
            "ethernet": "Four Ethernet ports; up to 9.4 Gbps wired speed (vendor stated)",
            "wireless_speed_gbps": 4.3,
            "coverage_sqft": 2500,
            "max_supported_devices": 200
        },
        "source_name": "eero official mesh Wi-Fi product comparison",
        "source_url": "https://prod.eero.com/support/articles/eero-mesh-wifi-product-comparison"
    },
    "eero-6-plus": {
        "status": "manufacturer_specs_found", "manufacturer": "eero",
        "hardware_revision_note": "Gateway and extender versions differ; this profile describes the gateway/router variant.",
        "specs": {
            "wifi_standard": "Dual-band Wi-Fi 6 (802.11ax)",
            "mimo": "2x2 at 2.4 GHz and 5 GHz",
            "wifi_channel_width_mhz": [20, 40, 80, 160],
            "ethernet": "2x Ethernet ports",
            "wired_speed_mbps": 940,
            "wireless_speed_mbps": 940,
            "coverage_sqft": 1500,
            "max_supported_devices": 75
        },
        "source_name": "eero official mesh Wi-Fi product comparison",
        "source_url": "https://prod.eero.com/support/articles/eero-mesh-wifi-product-comparison"
    },

    "titan-kn-1811": {
        "status":"manufacturer_specs_found","manufacturer":"Keenetic",
        "hardware_revision_note":"Titan KN-1811 only; do not merge newer KN-1812 Wi-Fi 7 specifications.",
        "specs":{"cpu":"MediaTek MT7622B dual-core 1.35 GHz","ram_mb":512,"ram_type":"DDR3","flash_mb":256,"wifi_class":"AX3200","wifi_max_theoretical_mbps":{"2.4GHz":800,"5GHz":2402},"ethernet":"5x Gigabit Ethernet + 1x 2.5GbE","usb":"1x USB 2.0 + 1x USB 3.0","vpn":["WireGuard","OpenVPN","IPsec","SSTP"],"features":["Mesh","Multi-WAN","DHCP","NAT","SPI firewall","QoS"]},
        "source_name":"Keenetic Titan KN-1811 official specifications","source_url":"https://keenetic.com/en/keenetic-titan-kn-1811"
    },
    "wsr-5400ax6s": {
        "status":"manufacturer_specs_found","manufacturer":"Buffalo",
        "hardware_revision_note":"Japan-market WSR-5400AX6S series; regional suffixes and firmware feature support may vary.",
        "specs":{"wifi_standard":"Wi-Fi 6 (IEEE 802.11ax)","wifi_max_theoretical_mbps":{"5GHz":4803,"2.4GHz":573},"mimo":{"5GHz":"4x4","2.4GHz":"2x2"},"ethernet":"1x Gigabit WAN + 4x Gigabit LAN","mesh":"Wi-Fi EasyMesh","features":["MU-MIMO","OFDMA","Beamforming","IPv6","Advanced QoS","SPI firewall"]},
        "source_name":"Buffalo WSR-5400AX6S official announcement and specifications","source_url":"https://www.buffalo.jp/press/detail/20210603-02.html"
    },
    "x5000r": {
        "status":"manufacturer_specs_found","manufacturer":"TOTOLINK",
        "hardware_revision_note":"X5000R product page; check device label and hardware revision before firmware or compatibility decisions.",
        "specs":{"wifi_standard":"Wi-Fi 6 (IEEE 802.11ax)","wifi_class":"AX1800","wifi_max_theoretical_mbps":{"5GHz":1201,"2.4GHz":573.5},"mimo":{"5GHz":"2x2","2.4GHz":"2x2"},"ethernet":"1x Gigabit WAN + 4x Gigabit LAN","usb":"1x USB 3.0","features":["WPA3","DHCP","VPN server","Smart QoS","Guest network","Parental controls"]},
        "source_name":"TOTOLINK X5000R official product specifications","source_url":"https://m.totolink.net/portal/article/index/id/393/cid/16.html"
    },
    "wsr-3200ax4s": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Buffalo",
        "hardware_revision_note": "WSR-3200AX4S Japanese-market model; regional radio regulations and firmware differ.",
        "specs": {
            "wifi_class": "AX3200",
            "wifi_standard": "Dual-band Wi-Fi 6 (802.11ax)",
            "wifi_max_theoretical_mbps": {"2.4GHz":800,"5GHz":2401},
            "spatial_streams": {"2.4GHz":"4x4","5GHz":"4x4"},
            "ethernet": "1x Gigabit INTERNET/WAN + 4x Gigabit LAN",
            "antennas": "Internal antennas: 4 for 5GHz and 4 for 2.4GHz (shared)",
            "security": ["WPA3 Personal","WPA2 Personal","WPA2/WPA3 Personal"],
            "other": ["Wi-Fi EasyMesh","Advanced QoS","SPI firewall","USB sharing"]
        },
        "source_name": "Buffalo WSR-3200AX4S official product specifications",
        "source_url": "https://www.buffalo.jp/product/detail/wsr-3200ax4s-bk.html"
    },
    "a720r": {
        "status": "manufacturer_specs_found",
        "manufacturer": "TOTOLINK",
        "specs": {
            "wifi_class": "AC1200",
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac/a/b/g/n)",
            "wifi_max_theoretical_mbps": {"2.4GHz":300,"5GHz":867},
            "ethernet": "1x 100Mbps WAN + 2x 100Mbps LAN",
            "antennas": "2x 2.4GHz 5dBi fixed + 2x 5GHz 5dBi fixed",
            "qos": "Per-terminal bandwidth control by IP",
            "other": ["IP/port/MAC/URL filtering","Port forwarding","Multiple SSIDs"]
        },
        "source_name": "TOTOLINK A720R official specifications",
        "source_url": "https://m.totolink.net/portal/article/index/id/309/cid/18.html"
    },
    "a3002ru": {
        "status": "manufacturer_specs_found",
        "manufacturer": "TOTOLINK",
        "hardware_revision_note": "Base A3002RU profile; A3002RU-V2 is a separate hardware revision and should not be assumed identical.",
        "specs": {
            "wifi_class": "AC1200 (manufacturer aggregate label)",
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac/a/b/g/n)",
            "wifi_max_theoretical_mbps": {"2.4GHz":800,"5GHz":867},
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "usb": "1x USB 2.0",
            "antennas": "2x 5dBi fixed 2.4GHz + 2x 5dBi fixed 5GHz",
            "other": ["QoS bandwidth control","IPv6","Port forwarding","IP/port/MAC/URL filtering","USB FTP/Samba/DLNA"]
        },
        "source_name": "TOTOLINK A3002RU official specifications",
        "source_url": "https://m.totolink.net/portal/article/index/id/114/cid/18.html"
    },
    "4g09": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Tenda",
        "hardware_revision_note": "4G09 AC1200 LTE Cat 6; LTE bands are region-specific.",
        "specs": {
            "cellular": "LTE Cat 6, up to 300 Mbps downlink and 50 Mbps uplink",
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac/b/g/n)",
            "wifi_max_theoretical_mbps": {"2.4GHz":300,"5GHz":867},
            "ethernet": "1x Gigabit LAN/WAN + 1x Gigabit LAN",
            "sim": "2FF SIM card slot",
            "cellular_bands": "FDD-LTE B1/B3/B5/B7/B8/B20/B28; TDD-LTE B38/B40/B41 (regional band combinations)",
            "antennas": "2 detachable 4G/3G antennas + 2 internal Wi-Fi antennas",
            "other": ["Auto APN","SMS/USSD","wired WAN failover"]
        },
        "source_name": "Tenda 4G09 official datasheet",
        "source_url": "https://www.tendacn.com/prod/api/download/3588"
    },
    "mb110-4g": {
        "status": "manufacturer_specs_found",
        "manufacturer": "MERCUSYS",
        "hardware_revision_note": "MB110-4G V1/V2/V2.20 variants exist; regional LTE bands differ. Profile summarizes manufacturer-listed common specifications.",
        "specs": {
            "cellular": "LTE Cat 4, up to 150 Mbps downlink and 50 Mbps uplink",
            "wifi_standard": "Wi-Fi 4 (802.11b/g/n), 2.4 GHz",
            "wifi_max_theoretical_mbps": {"2.4GHz":300},
            "ethernet": "1x 10/100 LAN/WAN + 1x 10/100 LAN",
            "sim": "Nano SIM",
            "max_wifi_clients": 32,
            "cellular_bands": "EU and UN versions have different LTE/UMTS bands; check the regional label",
            "other": ["DHCP server and address reservation","IPv4/IPv6","SPI firewall","OpenVPN/L2TP/PPTP features listed by manufacturer"]
        },
        "source_name": "MERCUSYS MB110-4G official product specifications",
        "source_url": "https://www.mercusys.com/en/product/5g-4g-router/mb110-4g/v2.20/"
    },
    "fastmile-gateway-4": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Nokia",
        "hardware_revision_note": "FastMile Gateway 4; operator-specific radio band and port configurations may vary.",
        "specs": {
            "cellular": "5G fixed wireless access gateway, 3GPP Release 16, 4G/5G dual connectivity and carrier aggregation",
            "cellular_capability": "Up to 4-carrier aggregation and 300 MHz bandwidth (manufacturer announcement)",
            "wifi_standard": "Dual-band Wi-Fi 7",
            "wifi_capacity": "Up to 4 Gbps aggregate Wi-Fi capacity (manufacturer claim)",
            "antennas": "High-gain antennas up to 8 dBi; 8Rx variant available on request",
            "software": "Nokia Corteca software and mesh Wi-Fi management"
        },
        "source_name": "Nokia FastMile Gateway 4 official product page and launch announcement",
        "source_url": "https://www.nokia.com/broadband-access/in-home-connectivity/fastmile-fwa/5g-gateway-4/"
    },
    "armor-g5": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Zyxel",
        "specs": {
            "wifi_class": "AX6000",
            "wifi_standard": "Wi-Fi 6 (802.11ax), 12 spatial streams",
            "cpu": "64-bit quad-core 2.2 GHz processor",
            "antennas": "13 high-gain antennas (manufacturer specification)",
            "ethernet": "10G Multi-Gig Ethernet LAN port; additional port count not stated in cited announcement",
            "vpn": "OpenVPN support",
            "max_connections": "30+ simultaneous connections (manufacturer claim)"
        },
        "source_name": "Zyxel Armor G5 official product announcement",
        "source_url": "https://www.zyxel.com/uk/en-gb/newsroom/press-releases/zyxels-armor-g5-router-unleashes-full-power-of-wifi-6-for-home-users"
    },
    "dwr-930m": {
        "status": "manufacturer_specs_found",
        "manufacturer": "D-Link",
        "hardware_revision_note": "Revision A1_v100; cellular bands and eSIM support depend on the regional hardware version.",
        "specs": {
            "cellular": "LTE Cat 4, up to 150 Mbps downlink and 50 Mbps uplink",
            "cellular_bands": "FDD-LTE B1/B3/B7/B8/B20; TDD-LTE B38/B40; UMTS B1/B8",
            "wifi_standard": "Wi-Fi 4 (802.11b/g/n), 2.4 GHz",
            "wifi_max_theoretical_mbps": {"2.4GHz":300},
            "sim": "1x Micro SIM; eSIM optional on some revisions",
            "antennas": "Internal LTE antenna, 1x2 MIMO; 2 internal Wi-Fi antennas",
            "battery": "3000 mAh Li-ion; manufacturer claim up to 12 hours",
            "usb": "Micro-USB charging and OTG power-bank feature"
        },
        "source_name": "D-Link DWR-930M official product page and datasheet",
        "source_url": "https://www.dlink.com/middle-east/en/products/dwr-930m-4g-lte-mobile-router"
    },
    "rbd52g": {
        "status": "manufacturer_specs_found",
        "manufacturer": "MikroTik",
        "hardware_revision_note": "hAP ac² product code RBD52G-5HacD2HnD-TC; US and international radio frequency ranges differ.",
        "specs": {
            "cpu": "Qualcomm Atheros IPQ-4018, quad-core 488–896 MHz (auto)",
            "ram_mb": 128,
            "flash_mb": 16,
            "wifi_class": "AC1200",
            "wifi_max_theoretical_mbps": {"2.4GHz":300,"5GHz":867},
            "mimo": {"2.4GHz":"2x2","5GHz":"2x2"},
            "ethernet": "5x Gigabit Ethernet",
            "usb": "1x USB Type-A",
            "poe": "Passive PoE-in (18–28V); DC jack 12–30V"
        },
        "source_name": "MikroTik hAP ac² official product specifications",
        "source_url": "https://mikrotik.com/product/hap_ac2"
    },
    "airport-extreme-a1521": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Apple",
        "hardware_revision_note": "AirPort Extreme 802.11ac tower, model A1521; this profile does not apply to older flat AirPort Extreme models.",
        "specs": {
            "wifi_standard": "Simultaneous dual-band 802.11a/b/g/n/ac",
            "spatial_streams": "Six-element beamforming antenna array; 802.11ac 3-stream design",
            "ethernet": "1x Gigabit WAN + 3x Gigabit LAN",
            "usb": "1x USB 2.0 for printer or storage sharing",
            "power": "Built-in power supply, 100–240V AC",
            "max_users": 50,
            "features": ["NAT","DHCP","PPPoE","IPv6","NAT firewall","VPN passthrough"]
        },
        "source_name": "Apple AirPort Extreme 802.11ac official technical specifications",
        "source_url": "https://support.apple.com/en-gb/112419"
    },
    "wf2780": {
        "status": "manufacturer_specs_found",
        "manufacturer": "NETIS",
        "hardware_revision_note": "WF2780 V3 is shown in the manufacturer package contents; confirm the device hardware version before firmware decisions.",
        "specs": {
            "wifi_class": "AC1200",
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac/a/b/g/n)",
            "wifi_max_theoretical_mbps": {"2.4GHz":300,"5GHz":867},
            "chipset": "Realtek RTL8197FH-VG5 + RTL8812FR-CG + RTL8367RB-VC-CG",
            "ram_mb": 128,
            "flash_mb": 8,
            "ethernet": "1x Gigabit WAN + 4x Gigabit LAN",
            "antennas": "4x external fixed 5 dBi antennas",
            "other": ["Mesh","Multi-SSID","Bandwidth control","VPN passthrough","Virtual server/DMZ"]
        },
        "source_name": "NETIS WF2780 official product specifications",
        "source_url": "https://www.netis-systems.com/products/WF2780.html"
    },
    "b612": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Huawei",
        "hardware_revision_note": "Profile is for Huawei B612s-25d product-description revision 02; other B612 suffixes may differ.",
        "specs": {
            "cellular": "LTE FDD up to 300 Mbps downlink / 50 Mbps uplink; LTE TDD up to 210/10 Mbps",
            "cellular_mimo": "4x4 MIMO on supported LTE bands",
            "wifi_standard": "Wi-Fi 4 (802.11b/g/n), 2.4 GHz",
            "wifi_max_theoretical_mbps": {"2.4GHz":300},
            "ethernet": "3x Ethernet LAN + 1x configurable LAN/WAN",
            "sim": "Micro-SIM",
            "phone": "1x RJ11; VoLTE/CS voice depends on variant and carrier",
            "antennas": "2x external LTE antenna ports (SMA)"
        },
        "source_name": "Huawei B612s-25d official product description (Huawei proprietary document)",
        "source_url": "https://cdn.rfwel.com/legwdi/techdocs/B612.pdf"
    },
    "b622": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Huawei / OEM CPE variant",
        "hardware_revision_note": "Profile is for B622-335 product-description Issue 01 (2021); other B622 suffixes and operator firmware may differ.",
        "specs": {
            "cellular": "LTE Cat 6+, 3GPP Release 11; up to 400 Mbps downlink / 75 Mbps uplink (256QAM/64QAM conditions)",
            "cellular_bands": "B1/B3/B7/B8/B20/B38/B40/B41/B42/B43; UMTS B1/B8",
            "wifi_standard": "Dual-band 802.11b/g/n + 802.11a/n/ac/ax",
            "wifi_max_theoretical_mbps": {"2.4GHz":300,"5GHz":1200},
            "mimo": {"2.4GHz":"2x2","5GHz":"2x2"},
            "ethernet": "1x Gigabit LAN/WAN + 3x Gigabit LAN",
            "max_wifi_clients": 64,
            "vpn": ["L2TP client","PPTP client (optional)"]
        },
        "source_name": "B622-335 LTE CPE product description, Issue 01 (OEM document)",
        "source_url": "https://mikrotech.co.za/wp-content/uploads/2022/08/HW-B622-335.pdf"
    },
    "4a-gigabit": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Xiaomi",
        "hardware_revision_note": "Mi Router 4A Gigabit Edition; do not merge specifications for the non-Gigabit 4A or 4A 100M variants.",
        "specs": {
            "cpu": "MediaTek MT7621A dual-core 880 MHz",
            "ram_mb": 128,
            "ram_type": "DDR3",
            "flash_mb": 16,
            "storage_type": "NOR flash",
            "wifi_class": "AC1200",
            "wifi_max_theoretical_mbps": {"2.4GHz":300,"5GHz":867},
            "mimo": {"2.4GHz":"2x2","5GHz":"2x2"},
            "ethernet": "1x Gigabit WAN + 2x Gigabit LAN",
            "antennas": "4 external antennas: 2x 2.4GHz 5dBi + 2x 5GHz 6dBi",
            "software": "MiWiFi ROM based on customized OpenWrt"
        },
        "source_name": "Xiaomi Mi Router 4A Gigabit Edition official specifications",
        "source_url": "https://www.mi.com/global/product/mi-router-4a-gigabit-edition/specs/"
    },
    "rt3200": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Belkin",
        "hardware_revision_note": "Belkin RT3200 AX3200 model; hardware revision and region may affect firmware support.",
        "specs": {
            "wifi_class": "AX3200",
            "wifi_standard": "Dual-band Wi-Fi 6 (802.11ax)",
            "ethernet": "Gigabit Ethernet ports: 1x Internet/WAN + 4x LAN",
            "antennas": "4 internal antennas",
            "usb": "1x USB 2.0",
            "security": ["WPA2 Personal","WPA3 Personal","WPA2/WPA3 mixed","WPA2/WPA3 Enterprise"],
            "other": ["UPnP","EasyMesh (with supported firmware)"]
        },
        "source_name": "Belkin RT3200 official user guide specifications",
        "source_url": "https://s3.belkin.com/support/assets/belkin/userguide/RT3200_USERGUIDE_LNKPG-00736%20RevB00.pdf"
    },
    "rt1800": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Belkin",
        "hardware_revision_note": "Belkin RT1800 AX1800 model; confirm hardware revision before firmware or compatibility decisions.",
        "specs": {
            "wifi_class": "AX1800",
            "wifi_standard": "Dual-band Wi-Fi 6 (802.11ax)",
            "ethernet": "Gigabit Ethernet ports: 1x Internet/WAN + 4x LAN",
            "antennas": "4 internal antennas",
            "usb": "1x USB 3.0",
            "security": ["WPA2 Personal","WPA3 Personal","WPA2/WPA3 mixed"],
            "other": ["UPnP","EasyMesh (with supported firmware)"]
        },
        "source_name": "Belkin RT1800 official user guide specifications",
        "source_url": "https://s3.belkin.com/support/assets/belkin/userguide/RT1800_USERGUIDE_INTL_LNKPG-00761_RevC00.pdf"
    },
    "mg8702": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Motorola",
        "hardware_revision_note": "MG8702 DOCSIS 3.1 cable modem/router; provider certification and firmware vary.",
        "specs": {
            "modem": "DOCSIS 3.1; backward compatible with DOCSIS 3.0 32x8",
            "wifi_class": "AC3200",
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac)",
            "wifi_max_theoretical_mbps": {"2.4GHz":1000,"5GHz":2167},
            "mimo": "4x4 MU-MIMO",
            "ethernet": "4x Gigabit Ethernet LAN",
            "usb": "1x USB 3.0 host",
            "security": ["SPI firewall","IP/MAC/port filtering","VPN passthrough"],
            "other": ["DHCP server/client","NAT","Port forwarding/DMZ","Guest Wi-Fi"]
        },
        "source_name": "Motorola MG8702 official datasheet",
        "source_url": "https://en-us.support.motorola.com/ci/fattach/get/83435422/1708540807/redirect/1/filename/Motorola%2BMG8702%2BData%2BSheet%2B-%2B2.23.23.pdf"
    },
    "mg7700": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Motorola",
        "hardware_revision_note": "MG7700 DOCSIS 3.0 cable modem/router; published datasheet revision 04018.",
        "specs": {
            "modem": "DOCSIS 3.0, 24 downstream x 8 upstream channel bonding",
            "wifi_class": "AC1900",
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac)",
            "wifi_max_theoretical_mbps": {"2.4GHz":600,"5GHz":1300},
            "mimo": "3x3 MIMO",
            "ethernet": "4x Gigabit Ethernet LAN",
            "antennas": "3 internal dual-band antennas",
            "security": ["SPI firewall","IP/MAC/port filtering","VPN passthrough"],
            "other": ["DHCP server/client","NAT","Port forwarding/DMZ","Guest Wi-Fi"]
        },
        "source_name": "Motorola MG7700 official product guides and datasheet listing",
        "source_url": "https://help.motorolanetwork.com/kb/mg7700/mg7700-product-guides"
    },
    "mh7022": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Motorola",
        "hardware_revision_note": "MH7022 is a kit with one router and one satellite; each individual unit is model MH7021.",
        "specs": {
            "wifi_class": "AC2200",
            "wifi_standard": "Tri-band Wi-Fi 5 (802.11ac Wave 2) mesh",
            "wifi_max_theoretical_mbps": {"2.4GHz":400,"5GHz_clients":866,"5GHz_backhaul":866},
            "mimo": "2x2 on each of three radios",
            "ethernet": "Router: 1x Gigabit WAN + 1x Gigabit LAN; satellite: 2x Gigabit LAN",
            "mesh": "Dedicated 5GHz wireless backhaul; kit includes one router and one satellite",
            "security": "WPA2-AES",
            "other": ["Band steering","Seamless AP roaming","MU-MIMO","Air-time fairness"]
        },
        "source_name": "Motorola MH702x official datasheet",
        "source_url": "https://en-ca.support.motorola.com/ci/fattach/get/82900576/1703022879/redirect/1/filename/MH702x-DataSheet-32320.pdf"
    },
    "surfboard-g36": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ARRIS / SURFboard",
        "hardware_revision_note": "SURFboard G36 cable modem/router; DOCSIS cable compatibility is limited to supported cable ISPs and is not suitable for DSL or fiber ONTs.",
        "specs": {
            "modem": "DOCSIS 3.1; up to 32x8 DOCSIS 3.0 channels plus 2x2 OFDM/OFDMA DOCSIS 3.1 channels",
            "wifi_class": "AX3000",
            "wifi_standard": "Dual-band Wi-Fi 6 (802.11ax)",
            "wifi_max_theoretical_mbps": {"2.4GHz_plus_5GHz":3000},
            "ethernet": "1x 2.5GbE + 4x 1GbE",
            "coax": "1x F-type cable modem connector",
            "security": ["WPA","WPA2","WPA3","AES"],
            "other": ["IPv4/IPv6","Guest network","Parental controls via SURFboard Central"]
        },
        "source_name": "ARRIS SURFboard G36 official product specifications",
        "source_url": "https://arris.my.salesforce-sites.com/consumers/ConsumerProductDetail?c=SURFboard+Gateways&p=a0h4Q00000ZuW2ZQAV&pageIdentifier=specs"
    },
    "fritzbox-6850-5g": {
        "status": "manufacturer_specs_found",
        "manufacturer": "AVM",
        "hardware_revision_note": "FRITZ!Box 6850 5G; distinguish the 5G model from the 6850 LTE and 6860 5G.",
        "specs": {
            "cellular": "5G NR 3GPP Release 16; LTE Advanced Pro Cat 20; UMTS/HSPA+",
            "cellular_peak_mbps": {"5G_downlink": 1300, "5G_uplink": 600, "LTE_downlink": 1300, "LTE_uplink": 211},
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac) and Wi-Fi 4 (802.11n)",
            "wifi_max_theoretical_mbps": {"2.4GHz": 400, "5GHz": 866},
            "ethernet": "4x Gigabit LAN",
            "usb": "1x USB 3.0",
            "sim": "Mini-SIM",
            "vpn": ["WireGuard", "IPsec"]
        },
        "source_name": "AVM FRITZ!Box 6850 5G official technical specifications",
        "source_url": "https://fritz.com/en/products/fritz-box-6850-5g-20003180"
    },
    "ac10u": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Tenda",
        "hardware_revision_note": "AC10U AC1200 variant; do not merge with AC10U V2 or similarly named regional revisions without checking the label.",
        "specs": {
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac Wave 2)",
            "wifi_class": "AC1200",
            "wifi_max_theoretical_mbps": {"2.4GHz": 300, "5GHz": 867},
            "ethernet": "1x Gigabit WAN + 3x Gigabit LAN",
            "usb": "1x USB 2.0",
            "antennas": "4x external dual-band antennas",
            "cpu": "1GHz CPU (model not specified in cited datasheet)",
            "features": ["MU-MIMO", "Beamforming", "VPN client/server"]
        },
        "source_name": "Tenda AC10U official datasheet",
        "source_url": "https://www.tenda.cz/sites/Upload/AC10U/AC10U_DS.pdf"
    },


    "n4": {
        "status": "manufacturer_specs_found",
        "manufacturer": "NETIS",
        "hardware_revision_note": "NETIS N4 AC1200; cited manufacturer page lists hardware package N4 v3. Confirm exact hardware revision.",
        "specs": {
            "wifi_standard": "Dual-band Wi-Fi 5 (802.11ac)",
            "wifi_class": "AC1200",
            "wifi_max_theoretical_mbps": {"2.4GHz": 300, "5GHz": 867},
            "ethernet": "1x 10/100 WAN + 2x 10/100 LAN",
            "antennas": "4x external 5dBi antennas",
            "wireless_modes": ["AP", "Repeater", "WISP", "Client"],
            "features": ["Multi-SSID", "Bandwidth control", "Access control", "VPN pass-through"]
        },
        "source_name": "NETIS N4 official product specification page",
        "source_url": "https://www.netisru.com/products/N4.html"
    },
    "airport-express-a1392": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Apple",
        "hardware_revision_note": "AirPort Express 802.11n, 2nd generation (A1392).",
        "specs": {
            "wifi_standard": "Simultaneous dual-band 802.11a/b/g/n",
            "ethernet": "1x 10/100BASE-T WAN + 1x 10/100BASE-T LAN",
            "usb": "1x USB 2.0 for printer sharing",
            "audio": "3.5mm analog/optical digital audio output",
            "security": ["WPA/WPA2","WPA/WPA2 Enterprise","NAT firewall","MAC filtering"],
            "features": ["DHCP","NAT","PPPoE","VPN passthrough","IPv6","AirPlay"]
        },
        "source_name": "Apple AirPort Express 802.11n (2nd generation) official technical specifications",
        "source_url": "https://support.apple.com/en-ae/112421"
    },
    "airport-time-capsule-a1470": {
        "status": "manufacturer_specs_found",
        "manufacturer": "Apple",
        "hardware_revision_note": "AirPort Time Capsule 802.11ac tower (A1470); 2TB and 3TB storage configurations were sold.",
        "specs": {
            "wifi_standard": "Simultaneous dual-band 802.11a/b/g/n/ac",
            "antennas": "Six-element beamforming antenna array",
            "ethernet": "1x Gigabit WAN + 3x Gigabit LAN",
            "usb": "1x USB 2.0 for printer or hard drive",
            "storage": ["2TB SATA hard drive","3TB SATA hard drive"],
            "security": ["WPA/WPA2","WPA/WPA2 Enterprise","NAT firewall","MAC filtering","Time-based access control"],
            "features": ["DHCP","NAT","PPPoE","VPN passthrough","IPv6","Time Machine backup"]
        },
        "source_name": "Apple AirPort Time Capsule 802.11ac official technical specifications",
        "source_url": "https://support.apple.com/en-mt/112420"
    },
    "nvg468mq": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ARRIS",
        "hardware_revision_note": "NVG468MQ Ethernet Voice Gateway; ISP-specific provisioning and firmware may limit access to its management interface.",
        "specs": {
            "wifi_standard": "Concurrent dual-band 802.11ac (5GHz) and 802.11b/g/n (2.4GHz)",
            "ethernet": "4x Gigabit Ethernet",
            "moca": "MoCA 2.0 LAN interface, up to 600Mbps",
            "voice": "Primary-line VoIP telephone service",
            "features": ["IPTV", "QoS", "Firewall", "Remote management"],
            "platform": "ARRIS 9x CPE software platform"
        },
        "source_name": "ARRIS NVG468MQ Ethernet Voice Gateway official datasheet",
        "source_url": "https://www.arris.com/globalassets/resources/data-sheets/nvg468mq.pdf"
    },

    "sbg8300": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ARRIS / SURFboard",
        "hardware_revision_note": "SBG8300 DOCSIS 3.1 cable gateway; provider compatibility must be checked before activation.",
        "specs": {
            "modem": "DOCSIS 3.1; 2x2 OFDM/OFDMA plus up to 32x8 DOCSIS 3.0 channels",
            "wifi_class": "AC2350",
            "wifi_standard": "Concurrent dual-band Wi-Fi 5 (802.11ac Wave 2)",
            "mimo": {"2.4GHz":"3x3 802.11n","5GHz":"4x4 802.11ac MU-MIMO"},
            "ethernet": "4x Gigabit Ethernet LAN",
            "processor": "Multi-processor architecture with ARM and Atom application processors (exact models not specified)",
            "security": ["WPA/WPA2","AES"],
            "other": ["Primary/secondary/guest SSIDs","IPv4/IPv6","SURFboard Manager"]
        },
        "source_name": "ARRIS SBG8300 original manufacturer datasheet (hosted by ISP)",
        "source_url": "https://www.sparklight.com/~/media/sharepoint/Documents/help-center/sbg8300_data_sheet-_rev_d.pdf"
    },

    "fd-i40-b2": {
        "status": "operator_specs_found",
        "source_type": "operator",
        "manufacturer": "Irancell",
        "hardware_revision_note": "FD-i40 B2 only. The official Irancell Business listing publishes only a limited feature summary; LTE category, band set, chipset, memory and Ethernet details are intentionally left unspecified.",
        "specs": {
            "cellular": "3G and 4G support (exact LTE category/bands not published in cited official listing)",
            "max_wifi_clients": 16,
            "network_service": "Irancell APN service support",
            "other": "Wireless connectivity; no unverified radio, port or chipset specifications added"
        },
        "source_name": "Irancell Business official product announcement for FD-i40 B2",
        "source_url": "https://shop.irancell.ir/fa/product/848/"
    },
    "nvg468mq": {
        "status": "manufacturer_specs_found",
        "manufacturer": "ARRIS",
        "hardware_revision_note": "NVG468MQ Ethernet Voice Gateway; service-provider firmware and provisioning may vary. Do not assume compatibility with every ISP build.",
        "specs": {
            "wifi_standard": "Concurrent dual-band 802.11b/g/n on 2.4GHz and 802.11ac on 5GHz",
            "wifi_mimo": {"2.4GHz": "3x3", "5GHz": "4x4"},
            "ethernet": "1x Gigabit Ethernet WAN + 4x Gigabit Ethernet LAN",
            "moca": "MoCA 2.0 Profile B, up to 600Mbps",
            "voice": "Single-port dual-line FXS",
            "usb": "USB 3.0 network interface",
            "security": ["Stateful packet inspection firewall", "VPN passthrough (PPTP, L2TP, IPsec)"],
            "management": ["TR-069/TR-098", "TR-104", "TR-111", "Web UI", "TR-064", "UPnP"]
        },
        "source_name": "ARRIS NVG468MQ official Ethernet Voice Gateway datasheet",
        "source_url": "https://www.arris.com/globalassets/resources/data-sheets/nvg468mq.pdf"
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
        "source_type": profile.get("source_type", "manufacturer"),
        "manufacturer_specs_found": profile.get("source_type", "manufacturer") == "manufacturer",
        "hardware_verified": False,
        "note": "Manufacturer-published model-level specifications; verify regional SKU, hardware revision and label on the actual device.",
    

}


def all_hardware_profiles(model_ids: list[str]) -> list[dict]:
    return [get_hardware_profile(model_id) for model_id in model_ids]
