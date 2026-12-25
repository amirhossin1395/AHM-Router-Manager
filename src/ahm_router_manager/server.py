"""Loopback-only local dashboard, simulator, and opt-in read-only protocol API. C-2026."""
from __future__ import annotations

import json
import ipaddress
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from ahm_router_manager import __version__
from ahm_router_manager.core.catalog import get_catalog, get_capabilities
from ahm_router_manager.core.hardware import get_hardware_profile, all_hardware_profiles
from ahm_router_manager.core.registry import default_registry
from ahm_router_manager.core.simulator import SIMULATOR
from ahm_router_manager.adapters.mikrotik import MikroTikRouterOSAdapter
from ahm_router_manager.adapters.openwrt_ubus import OpenWrtUbusAdapter
from ahm_router_manager.adapters.fritz_tr064 import FritzTR064Adapter
from ahm_router_manager.adapters.unifi_network import UniFiNetworkAdapter

STATIC_DIR = Path(__file__).parent / "static"
MAX_PROTOCOL_BODY = 8192
MAX_ACTION_BODY = 32768
MODEL_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,100}$")
PROTOCOLS = {
    "mikrotik": {"name": "MikroTik RouterOS REST",
                 "operations": ("system_resource", "interfaces", "ip_addresses"),
                 "write_operations": ("set_identity", "set_dns", "add_port_forward", "add_firewall_block", "add_simple_queue", "add_dhcp_reservation", "add_wireguard_peer")},
    "openwrt": {"name": "OpenWrt ubus",
                "operations": ("system_board", "system_info", "network_interfaces"),
                "write_operations": ("set_wifi", "set_dhcp_range", "add_firewall_block", "add_port_forward", "add_dhcp_reservation")},
    "fritz": {"name": "FRITZ!Box TR-064",
              "operations": ("device_description", "services"),
              "write_operations": ()},
    "unifi": {"name": "UniFi Network API",
              "operations": ("sites", "devices", "clients"),
              "write_operations": ()},
}

# Truthful, protocol-level feature map. This is not a model compatibility claim.
LIVE_CAPABILITY_DOMAINS = {
    "identity": {"status": "partial", "protocols": {"mikrotik": ["set_identity"]}},
    "dns": {"status": "partial", "protocols": {"mikrotik": ["set_dns"]}},
    "wifi": {"status": "partial", "protocols": {"openwrt": ["set_wifi"]}},
    "guest_wifi": {"status": "simulator_only", "protocols": {}},
    "lan": {"status": "simulator_only", "protocols": {}},
    "wan": {"status": "simulator_only", "protocols": {}},
    "dhcp": {"status": "partial", "protocols": {"openwrt": ["set_dhcp_range", "add_dhcp_reservation"], "mikrotik": ["add_dhcp_reservation"]}},
    "cellular_apn": {"status": "simulator_only", "protocols": {}},
    "ipv6": {"status": "simulator_only", "protocols": {}},
    "firewall": {"status": "partial", "protocols": {"mikrotik": ["add_firewall_block"], "openwrt": ["add_firewall_block"]}},
    "nat_port_forwarding": {"status": "partial", "protocols": {"mikrotik": ["add_port_forward"], "openwrt": ["add_port_forward"]}},
    "client_access": {"status": "simulator_only", "protocols": {}},
    "parental_controls": {"status": "simulator_only", "protocols": {}},
    "qos": {"status": "partial", "protocols": {"mikrotik": ["add_simple_queue"]}},
    "vpn": {"status": "partial", "protocols": {"mikrotik": ["add_wireguard_peer"]}},
    "mesh": {"status": "simulator_only", "protocols": {}},
    "backup_restore": {"status": "not_implemented", "protocols": {}},
    "firmware_update": {"status": "not_implemented", "protocols": {}},
    "reboot_factory_reset": {"status": "not_implemented", "protocols": {}},
}


def _live_capability_report():
    """Return explicit live-vs-simulator status without implying device certification."""
    return {
        "hardware_verified": False,
        "model_firmware_verified": False,
        "protocols": {
            key: {
                "name": value["name"],
                "read_operations": list(value["operations"]),
                "write_operations": list(value["write_operations"]),
                "write_status": "partial" if value["write_operations"] else "not_implemented",
            }
            for key, value in PROTOCOLS.items()
        },
        "domains": LIVE_CAPABILITY_DOMAINS,
        "status_definitions": {
            "partial": "Only the listed live operations are implemented; all other operations remain unavailable.",
            "simulator_only": "The dashboard may simulate this domain but sends no physical-router changes.",
            "not_implemented": "Neither a live write nor a supported simulator-to-device bridge is implemented.",
        },
    }


def _same_origin(handler):
    """Require a browser Origin matching this loopback server's Host header."""
    origin = handler.headers.get("Origin")
    host = handler.headers.get("Host", "")
    if not origin or not host:
        return False
    try:
        parsed = urlparse(origin)
        target = urlparse("//" + host)
        allowed_hosts = {"127.0.0.1", "localhost", "::1"}
        return (
            parsed.scheme in ("http", "https")
            and parsed.netloc.lower() == host.lower()
            and parsed.hostname in allowed_hosts
            and target.hostname in allowed_hosts
            and parsed.username is None
            and parsed.password is None
            and not parsed.path
            and not parsed.params
            and not parsed.query
            and not parsed.fragment
        )
    except ValueError:
        return False


def _read_json_body(headers, stream, limit: int):
    """Read one bounded JSON object; reject ambiguous framing and non-JSON bodies."""
    if headers.get("Content-Type", "").split(";", 1)[0].strip().lower() != "application/json":
        raise TypeError("Content-Type must be application/json.")
    if headers.get("Transfer-Encoding"):
        raise ValueError("Transfer-Encoding is not supported.")
    lengths = headers.get_all("Content-Length", [])
    if len(lengths) != 1 or not lengths[0].isdigit():
        raise ValueError("A single valid Content-Length header is required.")
    size = int(lengths[0])
    if size < 2 or size > limit:
        raise OverflowError("Invalid request size.")
    raw = stream.read(size)
    if len(raw) != size:
        raise ValueError("Incomplete request body.")
    try:
        data = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("Request body must contain valid UTF-8 JSON.") from None
    if not isinstance(data, dict):
        raise ValueError("A JSON object is required.")
    return data


def _openwrt_write_snapshot(adapter, operation: str, data: dict):
    import re
    if operation == 'set_wifi':
        section = data.get('section', '')
        if not isinstance(section, str) or not re.fullmatch(r'[A-Za-z0-9_]{1,32}', section): raise ValueError('A valid existing OpenWrt Wi-Fi UCI section name is required.')
        package = 'wireless'
        values = adapter.get_uci_config(package)
        sections = values.get('values') if isinstance(values, dict) else None
        item = sections.get(section) if isinstance(sections, dict) else None
        if not isinstance(item, dict) or item.get('.type') != 'wifi-iface':
            raise ValueError('The selected UCI section is not an existing Wi-Fi interface (wifi-iface).')
        encryption = item.get('encryption')
        if not isinstance(encryption, str) or encryption.lower() in ('none', 'open', 'wep', ''):
            raise ValueError('This Wi-Fi interface must already use a supported WPA encryption mode.')
        ssid = data.get('ssid'); key = data.get('wifi_password')
        if not isinstance(ssid, str) or not 1 <= len(ssid.encode('utf-8')) <= 32 or any(ord(c) < 32 for c in ssid):
            raise ValueError('SSID must be 1–32 UTF-8 bytes without control characters.')
        if not isinstance(key, str) or not 8 <= len(key.encode('utf-8')) <= 63 or any(ord(c) < 32 for c in key):
            raise ValueError('Wi-Fi passphrase must be 8–63 UTF-8 bytes without control characters.')
        before = {'ssid': item.get('ssid', ''), 'key': item.get('key', ''), 'encryption': encryption}
        after = {'ssid': ssid, 'key': key, 'encryption': encryption}
        return package, section, before, after, {'ssid': ssid, 'key': key}
    if operation == 'set_dhcp_range':
        section = data.get('section', 'lan')
        if section != 'lan': raise ValueError('Only the existing OpenWrt DHCP section named lan is supported.')
        package = 'dhcp'; values = adapter.get_uci_config(package)
        sections = values.get('values') if isinstance(values, dict) else None
        item = sections.get(section) if isinstance(sections, dict) else None
        if not isinstance(item, dict) or item.get('.type') != 'dhcp' or item.get('interface') != 'lan':
            raise ValueError('The existing UCI lan DHCP section was not found.')
        try: start = int(data.get('start')); limit = int(data.get('limit'))
        except (TypeError, ValueError): raise ValueError('DHCP start and limit must be integers.') from None
        lease = data.get('leasetime')
        if not 2 <= start <= 253 or not 1 <= limit <= 253 or start + limit > 254:
            raise ValueError('DHCP range must remain inside host offsets 2–254.')
        if not isinstance(lease, str) or not re.fullmatch(r'[1-9][0-9]{0,3}[smhd]', lease):
            raise ValueError('Lease time must use a value such as 12h, 30m, or 1d.')
        before = {'start': str(item.get('start', '')), 'limit': str(item.get('limit', '')), 'leasetime': str(item.get('leasetime', ''))}
        after = {'start': str(start), 'limit': str(limit), 'leasetime': lease}
        return package, section, before, after, after
    if operation in ('add_firewall_block', 'add_port_forward', 'add_dhcp_reservation'):
        if not isinstance(data.get('name'), str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,19}', data['name']):
            raise ValueError('Rule name must be 1–24 letters, digits, underscores or hyphens.')
        values = adapter.get_uci_config('firewall' if operation in ('add_firewall_block', 'add_port_forward') else 'dhcp')
        sections = values.get('values') if isinstance(values, dict) else None
        if not isinstance(sections, dict): raise RuntimeError('OpenWrt returned an unexpected UCI configuration.')
        prefix = {'add_firewall_block':'ahm_block_', 'add_port_forward':'ahm_pf_', 'add_dhcp_reservation':'ahm_host_'}[operation]
        section_name = prefix + data['name']
        if section_name in sections: raise ValueError('A UCI section with this AHM rule name already exists.')
        if operation in ('add_firewall_block', 'add_port_forward'):
            zones = [v for v in sections.values() if isinstance(v, dict) and v.get('.type') == 'zone']
            zone_names = {z.get('name') for z in zones}
            if not {'lan', 'wan'}.issubset(zone_names): raise ValueError('OpenWrt firewall must already define both lan and wan zones.')
        if operation == 'add_firewall_block':
            ip = data.get('source_ip')
            try: address = ipaddress.ip_address(ip)
            except ValueError: raise ValueError('Firewall source must be a private IPv4 address.') from None
            if not isinstance(address, ipaddress.IPv4Address) or not address.is_private or address.is_loopback or address.is_link_local:
                raise ValueError('Firewall source must be a private IPv4 address.')
            conflict = [v for v in sections.values() if isinstance(v, dict) and v.get('.type') == 'rule' and v.get('src') == 'lan' and v.get('src_ip') == str(address) and v.get('dest') == 'wan']
            if conflict: raise ValueError('An OpenWrt firewall rule already targets this source IP and WAN zone.')
            package='firewall'; section_type='rule'
            after={'name':'AHM block '+data['name'],'src':'lan','src_ip':str(address),'dest':'wan','family':'ipv4','target':'REJECT'}
            before=[]; payload={'section_type':section_type,'values':after}
            return package, section_name, before, after, payload
        if operation == 'add_port_forward':
            protocol=data.get('protocol')
            if protocol not in ('tcp','udp'): raise ValueError('Port-forward protocol must be TCP or UDP.')
            try: ext=int(data.get('external_port')); internal=int(data.get('internal_port')); address=ipaddress.ip_address(data.get('internal_ip'))
            except (TypeError,ValueError): raise ValueError('Port numbers and private IPv4 destination are required.') from None
            if not 1<=ext<=65535 or not 1<=internal<=65535 or not isinstance(address,ipaddress.IPv4Address) or not address.is_private or address.is_loopback or address.is_link_local:
                raise ValueError('Port numbers must be valid and destination must be a private IPv4 address.')
            conflict=[v for v in sections.values() if isinstance(v,dict) and v.get('.type')=='redirect' and v.get('src')=='wan' and str(v.get('src_dport',''))==str(ext) and protocol in str(v.get('proto','')).split()]
            if conflict: raise ValueError('A WAN redirect already uses this external port and protocol.')
            package='firewall'; section_type='redirect'
            after={'name':'AHM forward '+data['name'],'src':'wan','src_dport':str(ext),'dest':'lan','dest_ip':str(address),'dest_port':str(internal),'proto':protocol,'family':'ipv4'}
            before=[]; payload={'section_type':section_type,'values':after}
            return package, section_name, before, after, payload
        if operation == 'add_dhcp_reservation':
            mac=data.get('mac_address'); ip=data.get('address')
            if not isinstance(mac,str) or not re.fullmatch(r'(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}',mac): raise ValueError('A valid six-octet MAC address is required.')
            try: address=ipaddress.ip_address(ip)
            except (TypeError, ValueError): raise ValueError('A valid private IPv4 reservation address is required.') from None
            if not isinstance(address,ipaddress.IPv4Address) or not address.is_private or address.is_loopback or address.is_link_local: raise ValueError('A valid private IPv4 reservation address is required.')
            package='dhcp'; values=adapter.get_uci_config(package); sections=values.get('values',{})
            conflicts=[v for v in sections.values() if isinstance(v,dict) and v.get('.type')=='host' and (str(v.get('mac','')).upper()==mac.upper() or v.get('ip')==str(address))]
            if conflicts: raise ValueError('A DHCP host section already uses this MAC address or IP address.')
            section_name='ahm_host_'+data['name'];
            if section_name in sections: raise ValueError('A UCI DHCP host section with this name already exists.')
            package='dhcp'; section_type='host'
            after={'name':data['name'],'mac':mac.upper(),'ip':str(address)}
            before=[]; payload={'section_type':section_type,'values':after}
            return package, section_name, before, after, payload
    raise ValueError('Unsupported OpenWrt write operation.')



def _mikrotik_write_spec(adapter, operation: str, data: dict):
    if operation == 'set_identity':
        value = data.get('name')
        adapter._validate_identity(value)
        payload = {'name': value}
        return payload, adapter.get_identity(), {'name': value}, adapter.get_identity, lambda: adapter.set_identity(value), {'name': value}, 'Router identity changes are immediate; keep local access.'
    if operation == 'set_dns':
        value = adapter._validate_dns(data.get('servers'))
        payload = {'servers': value}
        return payload, adapter.get_dns(), {'servers': value}, adapter.get_dns, lambda: adapter.set_dns(value), {'servers': value}, 'DNS changes can affect name resolution for every client.'
    if operation == 'add_port_forward':
        name = adapter._validate_comment_name(data.get('name'))
        protocol = data.get('protocol')
        if not isinstance(protocol, str) or protocol.lower() not in ('tcp', 'udp'): raise ValueError('Port-forward protocol must be TCP or UDP.')
        protocol = protocol.lower()
        external = adapter._validate_port(data.get('external_port'), 'External port')
        internal = adapter._validate_port(data.get('internal_port'), 'Internal port')
        ip = adapter._validate_lan_ipv4(data.get('internal_ip'))
        comment = 'AHM-RM:PF:' + name
        expected = {'chain':'dstnat','action':'dst-nat','protocol':protocol,'dst-port':str(external),'in-interface-list':'WAN','to-addresses':ip,'to-ports':str(internal),'comment':comment}
        def getter():
            rules = adapter.get_nat_rules()
            if not isinstance(rules, list): raise RuntimeError('RouterOS returned an unexpected NAT rule list.')
            return [r for r in rules if isinstance(r, dict) and r.get('comment') == comment]
        before = getter()
        if before: raise ValueError('A port-forward rule with this AHM rule name already exists.')
        payload = {'name':name,'protocol':protocol,'external_port':external,'internal_ip':ip,'internal_port':internal}
        return payload, before, expected, getter, lambda: adapter.add_port_forward(**payload), expected, 'WARNING: this opens a port to the internet. Forward only an updated service protected by authentication and encryption; never expose router administration.'
    if operation == 'add_firewall_block':
        name = adapter._validate_comment_name(data.get('name'))
        ip = adapter._validate_lan_ipv4(data.get('source_ip'), 'Blocked device address')
        rules = adapter.get_filter_rules()
        if not isinstance(rules, list): raise RuntimeError('RouterOS returned an unexpected firewall filter list.')
        anchors = [r for r in rules if isinstance(r, dict) and r.get('chain') == 'forward' and r.get('action') == 'fasttrack-connection' and r.get('disabled') != 'true' and r.get('disabled') is not True and r.get('.id')]
        if not anchors: raise ValueError('No active forward-chain FastTrack anchor was found; refusing to guess firewall rule order.')
        anchor_id = str(anchors[0]['.id'])
        comment = 'AHM-RM:FW:' + name
        expected = {'chain':'forward','action':'drop','src-address':ip,'out-interface-list':'WAN','comment':comment}
        def getter():
            current = adapter.get_filter_rules()
            if not isinstance(current, list): raise RuntimeError('RouterOS returned an unexpected firewall filter list.')
            return [r for r in current if isinstance(r, dict) and r.get('comment') == comment]
        before = getter()
        if before: raise ValueError('A firewall block with this AHM rule name already exists.')
        payload = {'name':name,'source_ip':ip,'anchor_id':anchor_id}
        return payload, before, expected, getter, lambda: adapter.add_firewall_block(**payload), expected, 'Blocks this IPv4 device from forwarding traffic to the WAN. It does not block IPv6 or traffic to the router/LAN. Rule is inserted before FastTrack; no automatic removal is provided.'
    if operation == 'add_wireguard_peer':
        name = adapter._validate_comment_name(data.get('name'))
        interface = data.get('interface')
        public_key = data.get('public_key')
        allowed_address = data.get('allowed_address')
        endpoint_address = data.get('endpoint_address') or ''
        endpoint_port = data.get('endpoint_port') or 0
        keepalive = data.get('persistent_keepalive', 25)
        payload = adapter._wireguard_peer_payload(interface, public_key, allowed_address, keepalive, endpoint_address, endpoint_port, name)
        interfaces = adapter.get_wireguard_interfaces()
        if not isinstance(interfaces, list) or not any(isinstance(x, dict) and x.get('name') == interface for x in interfaces):
            raise ValueError('The selected existing WireGuard interface was not found. Create and configure the interface first.')
        peers = adapter.get_wireguard_peers()
        if not isinstance(peers, list): raise RuntimeError('RouterOS returned an unexpected WireGuard peer list.')
        desired_networks = [ipaddress.ip_network(x.strip(), strict=False) for x in payload['allowed-address'].split(',')]
        for peer in peers:
            if not isinstance(peer, dict) or peer.get('interface') != interface: continue
            if peer.get('public-key') == public_key: raise ValueError('This WireGuard public key is already registered on the interface.')
            current_allowed = peer.get('allowed-address', '')
            if isinstance(current_allowed, list): current_items = current_allowed
            else: current_items = str(current_allowed).split(',') if current_allowed else []
            for item in current_items:
                try: existing_network = ipaddress.ip_network(str(item).strip(), strict=False)
                except ValueError: raise ValueError('An existing peer has an unreadable Allowed Address; refusing to risk an overlapping route.') from None
                if any(existing_network.overlaps(n) for n in desired_networks):
                    raise ValueError('Allowed Address overlaps an existing WireGuard peer on this interface.')
        comment = payload['comment']
        def getter():
            current = adapter.get_wireguard_peers()
            if not isinstance(current, list): raise RuntimeError('RouterOS returned an unexpected WireGuard peer list.')
            return [x for x in current if isinstance(x, dict) and x.get('comment') == comment]
        before = getter()
        if before: raise ValueError('A WireGuard peer with this AHM rule name already exists.')
        setter = lambda: adapter.add_wireguard_peer(interface, public_key, allowed_address, keepalive, endpoint_address, endpoint_port, name)
        return payload, before, payload, getter, setter, payload, 'Adds one peer to an existing WireGuard interface only. It does not create interface IPs, routes, firewall allowances, NAT or a client configuration. Keep the peer private key on the remote device; only its public key is sent here.'
    if operation == 'add_simple_queue':
        name = adapter._validate_comment_name(data.get('name'))
        ip = adapter._validate_lan_ipv4(data.get('target_ip'), 'QoS target')
        try: up, down = int(data.get('upload_mbps')), int(data.get('download_mbps'))
        except (TypeError, ValueError): raise ValueError('QoS rates must be integer Mbps values.') from None
        if not 1 <= up <= 1000 or not 1 <= down <= 1000: raise ValueError('QoS upload and download limits must be 1–1000 Mbps.')
        comment = 'AHM-RM:QOS:' + name
        expected = {'name':'AHM-'+name,'target':ip+'/32','max-limit':str(up)+'M/'+str(down)+'M','comment':comment}
        def getter():
            queues = adapter.get_simple_queues()
            if not isinstance(queues, list): raise RuntimeError('RouterOS returned an unexpected simple queue list.')
            return [q for q in queues if isinstance(q, dict) and q.get('comment') == comment]
        before = getter()
        if before: raise ValueError('A QoS queue with this AHM rule name already exists.')
        payload = {'name':name,'target_ip':ip,'upload_mbps':up,'download_mbps':down}
        return payload, before, expected, getter, lambda: adapter.add_simple_queue(**payload), expected, 'Simple queues may not limit FastTracked traffic. Review the router FastTrack rules and queue order.'
    if operation == 'add_dhcp_reservation':
        name = adapter._validate_comment_name(data.get('name'))
        mac = data.get('mac_address')
        if not isinstance(mac, str) or not re.fullmatch(r'(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}', mac): raise ValueError('A valid six-octet MAC address is required.')
        mac = mac.upper()
        ip = adapter._validate_lan_ipv4(data.get('address'), 'Reserved address')
        dhcp_server = data.get('server')
        if not isinstance(dhcp_server, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,31}', dhcp_server): raise ValueError('A valid existing DHCP server name is required.')
        comment = 'AHM-RM:DHCP:' + name
        def getter():
            leases = adapter.get_dhcp_leases()
            if not isinstance(leases, list): raise RuntimeError('RouterOS returned an unexpected DHCP lease list.')
            return [x for x in leases if isinstance(x, dict) and (x.get('comment') == comment or str(x.get('mac-address','')).upper() == mac or x.get('address') == ip)]
        before = getter()
        if before: raise ValueError('A DHCP lease already uses this MAC address, IP address, or AHM rule name.')
        expected = {'address':ip,'mac-address':mac,'server':dhcp_server,'comment':comment}
        payload = {'name':name,'mac_address':mac,'address':ip,'server':dhcp_server}
        return payload, before, expected, getter, lambda: adapter.add_dhcp_reservation(**payload), expected, 'RouterOS does not probe static reservation addresses for conflicts. Verify the address is unused and belongs to the intended LAN.'
    raise ValueError('Unsupported RouterOS operation.')

def _protocol_plan(driver: str, data: dict):
    if driver == "openwrt":
        host, user, password = data.get("host", ""), data.get("username", ""), data.get("password", "")
        if not all(isinstance(x, str) for x in (host, user, password)) or not user or not password:
            raise ValueError("Router host and credentials are required.")
        try:
            port = int(data.get("port") or 443)
        except (TypeError, ValueError):
            raise ValueError("Port must be an integer.") from None
        if not 1 <= port <= 65535 or data.get("verify_tls", True) is not True:
            raise ValueError("Verified HTTPS and a valid port are mandatory.")
        operation = data.get("operation")
        adapter = OpenWrtUbusAdapter(host, user, password, port=port, verify_tls=True)
        adapter.login()
        package, section, before, after, payload = _openwrt_write_snapshot(adapter, operation, data)
        from ahm_router_manager.core.write_safety import issue
        token = issue(driver, host, port, operation, {"section": section, **payload}, before)
        safe_before = dict(before)
        safe_after = dict(after)
        if operation == "set_wifi":
            safe_before["key"] = "••••••••" if before["key"] else "(not set)"
            safe_after["key"] = "••••••••"
        warnings = {
            "set_wifi": "Changes the selected existing Wi-Fi interface. Clients may disconnect; keep wired access and an independent backup.",
            "set_dhcp_range": "Changes the LAN DHCP pool. Ensure the new range does not overlap static addresses.",
            "add_firewall_block": "Blocks one IPv4 LAN client from WAN. It does not block IPv6 or traffic to the router/LAN.",
            "add_port_forward": "WARNING: opens an internet-facing port. Forward only an updated service protected by authentication and encryption; never expose router administration.",
            "add_dhcp_reservation": "Check active DHCP leases and ensure the reserved IP is not already in use."
        }
        return {"ok": True, "plan_token": token, "expires_in_seconds": 90,
                "target": host, "operation": operation, "section": section,
                "before": safe_before, "after": safe_after,
                "warning": warnings.get(operation, "OpenWrt applies this change with a 90-second automatic rollback window.") + " UCI rollback window: 90 seconds. Keep wired/local access and an independent backup."}
    if driver != "mikrotik":
        raise ValueError("Live write preview is not implemented for this protocol.")
    host, user, password = data.get("host",""), data.get("username",""), data.get("password","")
    if not all(isinstance(x,str) for x in (host,user,password)) or not user or not password:
        raise ValueError("Router host and credentials are required.")
    port = int(data.get("port") or 443)
    if not 1 <= port <= 65535 or data.get("verify_tls", True) is not True:
        raise ValueError("Verified HTTPS and a valid port are mandatory.")
    op = data.get("operation")
    adapter = MikroTikRouterOSAdapter(host,user,password,port=port,verify_tls=True)
    payload,before,after,getter,setter,expected,warning = _mikrotik_write_spec(adapter,op,data)
    from ahm_router_manager.core.write_safety import issue
    token=issue(driver,host,port,op,payload,before)
    return {"ok":True,"plan_token":token,"expires_in_seconds":90,
            "target":host,"operation":op,"before":before,"after":after,
            "warning":warning + " Exact model and firmware remain unverified."}


def _protocol_commit(driver: str, data: dict):
    if data.get("confirm") is not True:
        raise ValueError("Explicit confirmation is required before committing a preview.")
    if driver == "openwrt":
        host, user, password = data.get("host", ""), data.get("username", ""), data.get("password", "")
        if not all(isinstance(x, str) for x in (host, user, password)) or not user or not password:
            raise ValueError("Router host and credentials are required.")
        try:
            port = int(data.get("port") or 443)
        except (TypeError, ValueError):
            raise ValueError("Port must be an integer.") from None
        if not 1 <= port <= 65535 or data.get("verify_tls", True) is not True:
            raise ValueError("Verified HTTPS and a valid port are mandatory.")
        operation = data.get("operation")
        adapter = OpenWrtUbusAdapter(host, user, password, port=port, verify_tls=True)
        adapter.login()
        package, section, before, after, payload = _openwrt_write_snapshot(adapter, operation, data)
        from ahm_router_manager.core.write_safety import consume, record
        plan = consume(data.get("plan_token", ""), driver, host, port, operation,
                       {"section": section, **payload})
        if before != plan["before"]:
            record(driver, operation, host, "rejected-stale-state")
            raise ValueError("Router state changed since preview. No change was applied; preview again.")
        try:
            if operation in ("add_firewall_block", "add_port_forward", "add_dhcp_reservation"):
                adapter.add_uci_section(package, payload["section_type"], section, payload["values"])
            else:
                adapter.set_uci_config(package, section, payload)
            adapter.apply_uci(timeout=90, rollback=True)
            config_after = adapter.get_uci_config(package)
            check_values = config_after.get("values", {}).get(section, {})
            if operation in ("set_wifi", "set_dhcp_range"):
                fields = ("ssid", "key") if operation == "set_wifi" else ("start", "limit", "leasetime")
                verified = all(str(check_values.get(k, "")) == str(after[k]) for k in fields)
            else:
                verified = check_values.get(".type") == payload["section_type"] and all(
                    str(check_values.get(k, "")) == str(v) for k, v in payload["values"].items()
                )
            if not verified:
                record(driver, operation, host, "verification-failed-rollback-pending")
                raise RuntimeError("OpenWrt read-back did not match the preview. Automatic rollback remains enabled.")
            adapter.confirm_uci()
        except Exception:
            record(driver, operation, host, "failed-or-rollback-pending")
            raise
        record(driver, operation, host, "applied-and-read-back")
        safe_before, safe_after = dict(before), dict(after)
        if operation == "set_wifi":
            safe_before["key"] = "••••••••" if before["key"] else "(not set)"
            safe_after["key"] = "••••••••"
        return {"ok": True, "driver": driver, "operation": operation, "section": section,
                "before": safe_before, "after": safe_after, "hardware_verified": False,
                "note": "UCI apply/read-back/confirm succeeded; exact device model and firmware remain unverified."}
    if driver != "mikrotik":
        raise ValueError("Live write commit is not implemented for this protocol.")
    host,user,password=data.get("host",""),data.get("username",""),data.get("password","")
    if not all(isinstance(x,str) for x in (host,user,password)) or not user or not password:
        raise ValueError("Router host and credentials are required.")
    port=int(data.get("port") or 443)
    if not 1 <= port <= 65535 or data.get("verify_tls",True) is not True:
        raise ValueError("Verified HTTPS and a valid port are mandatory.")
    op=data.get("operation")
    adapter=MikroTikRouterOSAdapter(host,user,password,port=port,verify_tls=True)
    payload,before,after,getter,setter,expected,warning=_mikrotik_write_spec(adapter,op,data)
    from ahm_router_manager.core.write_safety import consume, record
    plan=consume(data.get("plan_token",""),driver,host,port,op,payload)
    if getter() != plan["before"]:
        record(driver,op,host,"rejected-stale-state")
        raise ValueError("Router state changed since preview. No change was sent; preview again.")
    try:
        result=setter()
        current=result.get("current") if op in ("set_identity","set_dns") and isinstance(result,dict) else getter()
        if isinstance(expected,dict):
            matches = current if isinstance(current,list) else [current]
            verified = any(isinstance(item,dict) and all(str(item.get(k,"")) == str(v) for k,v in expected.items()) for item in matches)
        else:
            verified = current == expected
        if not verified:
            record(driver,op,host,"verification-failed")
            raise RuntimeError("RouterOS read-back did not match the preview.")
    except Exception:
        record(driver,op,host,"failed")
        raise
    record(driver,op,host,"applied-and-read-back")
    return {"ok":True,"driver":driver,"operation":op,"result":result,
            "read_back":current if op in ("set_identity","set_dns") else expected,
            "hardware_verified":False,"note":"Read-back succeeded; model/firmware remain unverified."}


def _protocol_write(driver: str, data: dict):
    raise ValueError("Direct writes are disabled. Use /plan then /commit.")
def _protocol_read(driver: str, data: dict):
    if driver not in PROTOCOLS:
        raise ValueError("Unknown protocol driver.")
    operation = data.get("operation")
    if operation not in PROTOCOLS[driver]["operations"]:
        raise ValueError("Unsupported read operation for this protocol.")
    host = data.get("host", "")
    if not isinstance(host, str) or len(host) > 253:
        raise ValueError("A valid local router host is required.")
    try:
        port = int(data.get("port") or (49000 if driver == "fritz" else 443))
    except (TypeError, ValueError):
        raise ValueError("Port must be an integer.") from None
    if not 1 <= port <= 65535:
        raise ValueError("Port must be between 1 and 65535.")
    verify_tls = data.get("verify_tls", True)
    if not isinstance(verify_tls, bool):
        raise ValueError("verify_tls must be a boolean.")

    username, password, api_key = data.get("username", ""), data.get("password", ""), data.get("api_key", "")
    for name, value in (("username", username), ("password", password), ("api_key", api_key)):
        if not isinstance(value, str) or len(value) > 1024:
            raise ValueError(f"{name} must be a string no longer than 1024 characters.")

    if driver == "mikrotik":
        adapter = MikroTikRouterOSAdapter(host, username, password, port=port, verify_tls=verify_tls)
        methods = {"system_resource": adapter.get_system_resource, "interfaces": adapter.get_interfaces,
                   "ip_addresses": adapter.get_ip_addresses}
    elif driver == "openwrt":
        adapter = OpenWrtUbusAdapter(host, username, password, port=port, verify_tls=verify_tls)
        adapter.login()
        methods = {"system_board": adapter.get_system_board, "system_info": adapter.get_system_info,
                   "network_interfaces": adapter.get_network_interfaces}
    elif driver == "fritz":
        adapter = FritzTR064Adapter(host, port=port)
        methods = {"device_description": adapter.get_device_description,
                   "services": adapter.discover_services}
    else:
        adapter = UniFiNetworkAdapter(host, api_key, port=port, verify_tls=verify_tls)
        site_id = data.get("site_id", "")
        if not isinstance(site_id, str) or len(site_id) > 128:
            raise ValueError("site_id must be a string no longer than 128 characters.")
        methods = {"sites": adapter.get_sites}
        if site_id:
            methods.update({"devices": lambda: adapter.get_devices(site_id),
                            "clients": lambda: adapter.get_clients(site_id)})
    if operation not in methods:
        raise ValueError("Required site identifier is missing.")
    return methods[operation]()


class Handler(BaseHTTPRequestHandler):
    server_version = "AHM-Router-Manager"
    sys_version = ""

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/audit":
            from ahm_router_manager.core.write_safety import events
            self._json({"events":events(),"secrets_recorded":False})
        elif path == "/api/health":
            self._json({"ok": True, "app": "AHM Router Manager", "version": __version__,
                        "mode": "simulator+limited-live-writes", "hardware_connected": False})
        elif path == "/api/protocols":
            self._json({"protocols": PROTOCOLS, "hardware_verified": False, "model_firmware_verified": False})
        elif path == "/api/live-capabilities":
            self._json(_live_capability_report())
        elif path == "/api/adapters":
            self._json({"adapters": [a.info().__dict__ for a in default_registry().all()]})
        elif path.startswith("/api/adapter/"):
            model_id = path.rsplit("/", 1)[-1]
            adapter = default_registry().get(model_id)
            if adapter is None:
                self._json({"error": "Unknown adapter"}, 404)
            else:
                self._json({"adapter": adapter.info().__dict__, "hardware_verified": False,
                            "hardware_io_enabled": False})
        elif path == "/api/models":
            self._json({"models": SIMULATOR.models()})
        elif path == "/api/catalog":
            models = get_catalog()
            researched = sum(1 for m in models if m["hardware"]["manufacturer_specs_found"])
            self._json({"models": models, "count": len(models),
                        "brand_count": len({m["brand_id"] for m in models}),
                        "hardware_profiles_researched": researched, "hardware_verified": False})
        elif path == "/api/hardware":
            models = get_catalog()
            profiles = all_hardware_profiles([m["id"] for m in models])
            self._json({"profiles": profiles, "count": len(profiles),
                        "manufacturer_specs_found": sum(1 for p in profiles if p["manufacturer_specs_found"]),
                        "hardware_verified": False})
        elif path.startswith("/api/hardware/"):
            model_id = path.rsplit("/", 1)[-1]
            if not MODEL_ID_RE.fullmatch(model_id) or model_id not in {m["id"] for m in get_catalog()}:
                self._json({"error": "Unknown model"}, 404)
            else:
                self._json({"hardware": get_hardware_profile(model_id)})
        elif path == "/api/capabilities":
            self._json({"capabilities": get_capabilities()})
        elif path.startswith("/api/state/"):
            model_id = path.rsplit("/", 1)[-1]
            try:
                self._json({"model": model_id, "state": SIMULATOR.state(model_id)})
            except KeyError:
                self._json({"error": "Unknown model"}, 404)
        elif path in ("/", "/index.html"):
            self._file("index.html", "text/html; charset=utf-8")
        elif path == "/styles.css":
            self._file("styles.css", "text/css; charset=utf-8")
        elif path == "/app.js":
            self._file("app.js", "text/javascript; charset=utf-8")
        elif path == "/catalog.js":
            self._file("catalog.js", "text/javascript; charset=utf-8")
        else:
            self._json({"error": "Not found"}, 404)

    def do_POST(self):
        path = urlparse(self.path).path
        if not _same_origin(self):
            return self._json({"error": "Same-origin loopback browser request required."}, 403)

        if path.startswith("/api/protocol/") and (path.endswith("/plan") or path.endswith("/commit")):
            try:
                data = _read_json_body(self.headers, self.rfile, MAX_PROTOCOL_BODY)
                parts = path.strip("/").split("/")
                if len(parts) != 4 or parts[:2] != ["api", "protocol"]:
                    return self._json({"error":"Invalid protocol route."},404)
                driver, stage = parts[2], parts[3]
                if stage == "plan":
                    result = _protocol_plan(driver, data)
                else:
                    if data.get("confirm") is not True:
                        return self._json({"error":"Explicit confirmation is required."},400)
                    result = _protocol_commit(driver, data)
                return self._json(result)
            except (TypeError, ValueError, KeyError) as error:
                return self._json({"error":str(error)},400)
            except Exception:
                return self._json({"error":"Router operation failed. Sensitive details were not logged."},502)

        if path.startswith("/api/protocol/") and path.endswith("/write"):
            try:
                data = _read_json_body(self.headers, self.rfile, MAX_PROTOCOL_BODY)
                parts = path.strip("/").split("/")
                if len(parts) != 4 or parts[0:2] != ["api", "protocol"] or parts[3] != "write":
                    return self._json({"error": "Invalid protocol route."}, 404)
                result = _protocol_write(parts[2], data)
                return self._json(result)
            except TypeError as error:
                return self._json({"error": str(error)}, 415)
            except OverflowError as error:
                return self._json({"error": str(error)}, 413)
            except (ValueError, KeyError) as error:
                return self._json({"error": str(error)}, 400)
            except RuntimeError as error:
                return self._json({"error": str(error)}, 502)
            except Exception:
                return self._json({"error": "Router configuration write failed; verify API permissions and firmware."}, 502)

        if path.startswith("/api/protocol/") and path.endswith("/read"):
            try:
                data = _read_json_body(self.headers, self.rfile, MAX_PROTOCOL_BODY)
                parts = path.strip("/").split("/")
                if len(parts) != 4 or parts[0:2] != ["api", "protocol"] or parts[3] != "read":
                    return self._json({"error": "Invalid protocol route."}, 404)
                driver = parts[2]
                result = _protocol_read(driver, data)
                return self._json({"ok": True, "driver": driver, "operation": data.get("operation"),
                                   "data": result, "hardware_verified": False,
                                   "note": "Live read response; hardware compatibility is not certified."})
            except TypeError as error:
                return self._json({"error": str(error)}, 415)
            except OverflowError as error:
                return self._json({"error": str(error)}, 413)
            except (ValueError, KeyError) as error:
                return self._json({"error": str(error)}, 400)
            except RuntimeError as error:
                return self._json({"error": str(error)}, 502)
            except Exception:
                return self._json({"error": "Protocol request failed; check router API, firmware and permissions."}, 502)

        if not path.startswith("/api/action/"):
            return self._json({"error": "Not found."}, 404)
        model_id = path[len("/api/action/"):]
        if not MODEL_ID_RE.fullmatch(model_id):
            return self._json({"error": "Invalid model identifier."}, 400)
        try:
            data = _read_json_body(self.headers, self.rfile, MAX_ACTION_BODY)
            if not isinstance(data.get("payload", {}), dict):
                return self._json({"error": "Action payload must be a JSON object."}, 400)
            result = SIMULATOR.action(model_id, data.get("action", ""), data.get("payload", {}))
            self._json(result)
        except TypeError as error:
            self._json({"error": str(error)}, 415)
        except OverflowError as error:
            self._json({"error": str(error)}, 413)
        except (ValueError, KeyError) as error:
            self._json({"error": str(error)}, 400)

    def _security_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=()")
        self.send_header("Content-Security-Policy",
                         "default-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; "
                         "object-src 'none'; base-uri 'none'; frame-ancestors 'none'")

    def _json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self._security_headers()
        self.end_headers()
        self.wfile.write(body)

    def _file(self, name, content_type):
        body = (STATIC_DIR / name).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache")
        self._security_headers()
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        # Never log request bodies, authorization headers, or query parameters.
        print("[AHM] " + fmt % args)


def main():
    host = os.environ.get("AHM_HOST", "127.0.0.1")
    try:
        port = int(os.environ.get("AHM_PORT", "8080"))
    except ValueError:
        raise SystemExit("AHM_PORT must be an integer.") from None
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise SystemExit("Loopback-only binding is required for this local manager.")
    if not 0 <= port <= 65535:
        raise SystemExit("AHM_PORT must be between 0 and 65535.")
    server = ThreadingHTTPServer((host, port), Handler)
    server.daemon_threads = True
    print(f"AHM Router Manager {__version__} at http://{host}:{server.server_port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
