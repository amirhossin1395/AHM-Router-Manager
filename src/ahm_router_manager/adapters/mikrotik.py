"""Read and narrowly allow-listed write operations for RouterOS REST. C-2026."""
from __future__ import annotations
import base64
import ipaddress
import re
from typing import Any
from ahm_router_manager.adapters.base import AdapterInfo, RouterAdapter
from ahm_router_manager.adapters.http_transport import SafeHTTP


class MikroTikRouterOSAdapter(RouterAdapter):
    key = "mikrotik-routeros-rest"

    def __init__(self, host: str, username: str, password: str, *, port: int = 443,
                 verify_tls: bool = True, timeout: float = 5.0):
        if not username or not password:
            raise ValueError("RouterOS credentials are required.")
        self.http = SafeHTTP(host, port=port, https=True, timeout=timeout, verify_tls=verify_tls)
        self.auth = (username, password)

    def info(self) -> AdapterInfo:
        return AdapterInfo(self.key, "MikroTik RouterOS REST",
            "RouterOS REST read API and explicitly allow-listed configuration writes.",
            "protocol-implemented-unverified",
            ("system-resource", "interfaces", "ip-addresses", "set-identity", "set-dns"))

    def _request(self, method: str, path: str, body: dict | None = None):
        return self.http.request(method, path, body=body, basic_auth=self.auth)

    def _get(self, path: str):
        return self._request("GET", "/rest/" + path.lstrip("/"))

    def get_system_resource(self) -> Any:
        return self._get("system/resource")

    def get_interfaces(self) -> Any:
        return self._get("interface")

    def get_ip_addresses(self) -> Any:
        return self._get("ip/address")

    @staticmethod
    def _validate_identity(name: str):
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,62}", name):
            raise ValueError("Identity must be 1-63 characters: letters, digits, dot, underscore or hyphen.")

    @staticmethod
    def _validate_dns(servers: str):
        if not isinstance(servers, str) or not servers or len(servers) > 255:
            raise ValueError("Provide one or more DNS IP addresses, separated by commas.")
        parts = [part.strip() for part in servers.split(",")]
        if not 1 <= len(parts) <= 4 or any(not part for part in parts):
            raise ValueError("Provide between one and four DNS IP addresses.")
        try:
            for part in parts:
                ipaddress.ip_address(part)
        except ValueError:
            raise ValueError("Every DNS server must be a valid IPv4 or IPv6 address.") from None
        return ",".join(parts)

    def get_identity(self):
        return self._get("system/identity")

    def get_dns(self):
        return self._get("ip/dns")

    def set_identity(self, name: str):
        self._validate_identity(name)
        previous = self.get_identity()
        self._request("POST", "/rest/system/identity/set", {"name": name})
        current = self.get_identity()
        return {"previous": previous, "current": current}

    def set_dns(self, servers: str):
        normalized = self._validate_dns(servers)
        previous = self.get_dns()
        self._request("POST", "/rest/ip/dns/set", {"servers": normalized})
        current = self.get_dns()
        return {"previous": previous, "current": current}

    @staticmethod
    def _validate_port(value: Any, label: str) -> int:
        try:
            port = int(value)
        except (TypeError, ValueError):
            raise ValueError(f"{label} must be an integer port.") from None
        if not 1 <= port <= 65535:
            raise ValueError(f"{label} must be between 1 and 65535.")
        return port

    @staticmethod
    def _validate_lan_ipv4(value: str, label: str = "LAN address") -> str:
        try:
            address = ipaddress.ip_address(value)
        except ValueError:
            raise ValueError(f"{label} must be a valid private IPv4 address.") from None
        if not isinstance(address, ipaddress.IPv4Address) or not address.is_private or address.is_loopback or address.is_link_local:
            raise ValueError(f"{label} must be a private unicast IPv4 address.")
        return str(address)

    @staticmethod
    def _validate_comment_name(value: str) -> str:
        if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,23}", value):
            raise ValueError("Rule name must be 1–24 letters, digits, underscores or hyphens.")
        return value

    def get_nat_rules(self):
        return self._get("ip/firewall/nat")

    def add_port_forward(self, name: str, protocol: str, external_port: int,
                         internal_ip: str, internal_port: int):
        name = self._validate_comment_name(name)
        if protocol not in ("tcp", "udp"):
            raise ValueError("Port-forward protocol must be TCP or UDP.")
        external_port = self._validate_port(external_port, "External port")
        internal_port = self._validate_port(internal_port, "Internal port")
        internal_ip = self._validate_lan_ipv4(internal_ip)
        comment = "AHM-RM:PF:" + name
        payload = {"chain":"dstnat", "action":"dst-nat", "protocol":protocol,
                   "dst-port":str(external_port), "in-interface-list":"WAN",
                   "to-addresses":internal_ip, "to-ports":str(internal_port),
                   "comment":comment}
        return self._request("POST", "/rest/ip/firewall/nat/add", payload)

    def get_filter_rules(self):
        return self._get("ip/firewall/filter")

    def add_firewall_block(self, name: str, source_ip: str, anchor_id: str):
        name = self._validate_comment_name(name)
        source_ip = self._validate_lan_ipv4(source_ip, "Blocked device address")
        if not isinstance(anchor_id, str) or not re.fullmatch(r"\*[A-Fa-f0-9]+", anchor_id):
            raise ValueError("Invalid RouterOS firewall anchor identifier.")
        payload = {"chain":"forward", "action":"drop", "src-address":source_ip,
                   "out-interface-list":"WAN", "comment":"AHM-RM:FW:" + name,
                   "place-before":anchor_id}
        return self._request("POST", "/rest/ip/firewall/filter/add", payload)

    def get_wireguard_interfaces(self):
        return self._get('interface/wireguard')

    def get_wireguard_peers(self):
        return self._get('interface/wireguard/peers')

    def _wireguard_peer_payload(self, interface: str, public_key: str, allowed_address: str,
                           persistent_keepalive: int, endpoint_address: str = '', endpoint_port: int = 0, name: str = ''):
        if not isinstance(interface, str) or not re.fullmatch(r'[A-Za-z0-9._-]{1,32}', interface):
            raise ValueError('Invalid WireGuard interface name.')
        if not isinstance(public_key, str) or not re.fullmatch(r'[A-Za-z0-9+/]{43}=', public_key):
            raise ValueError('WireGuard public key must be a 32-byte base64 key.')
        try:
            decoded = base64.b64decode(public_key, validate=True)
        except Exception:
            raise ValueError('Invalid WireGuard public key encoding.') from None
        if len(decoded) != 32:
            raise ValueError('WireGuard public key must decode to 32 bytes.')
        if not isinstance(allowed_address, str) or not allowed_address:
            raise ValueError('At least one Allowed Address CIDR is required.')
        allowed_networks = []
        for part in allowed_address.split(','):
            try: network = ipaddress.ip_network(part.strip(), strict=False)
            except ValueError: raise ValueError('Allowed Address must contain valid CIDR networks.') from None
            if not network.is_private or network.is_link_local or network.is_multicast or network.is_unspecified:
                raise ValueError('Allowed Address must use private IPv4 or IPv6 networks; default routes are not allowed.')
            if any(network.overlaps(existing) for existing in allowed_networks):
                raise ValueError('Allowed Address networks must not overlap each other.')
            allowed_networks.append(network)
        try: keepalive = int(persistent_keepalive)
        except (TypeError, ValueError): raise ValueError('Persistent keepalive must be an integer.') from None
        if not 0 <= keepalive <= 120: raise ValueError('Persistent keepalive must be 0–120 seconds.')
        payload = {'interface':interface,'public-key':public_key,'allowed-address':','.join(str(n) for n in allowed_networks),
                   'persistent-keepalive':str(keepalive)+'s','comment':'AHM-RM:WG:'+self._validate_comment_name(name)}
        if endpoint_address:
            if not isinstance(endpoint_address, str) or len(endpoint_address) > 253:
                raise ValueError('Invalid WireGuard endpoint host.')
            try: ipaddress.ip_address(endpoint_address)
            except ValueError:
                if not re.fullmatch(r'(?=.{1,253}$)(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)(?:\.(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?))*', endpoint_address):
                    raise ValueError('Endpoint must be an IP address or DNS hostname, not a URL.')
            payload['endpoint-address'] = endpoint_address
            payload['endpoint-port'] = str(self._validate_port(endpoint_port, 'WireGuard endpoint port'))
        elif endpoint_port not in (0, None, ''):
            raise ValueError('Endpoint port cannot be set without an endpoint address.')
        return payload

    def add_wireguard_peer(self, interface: str, public_key: str, allowed_address: str,\n                           persistent_keepalive: int, endpoint_address: str = '', endpoint_port: int = 0, name: str = ''):
        payload = self._wireguard_peer_payload(interface, public_key, allowed_address, persistent_keepalive, endpoint_address, endpoint_port, name)
        return self._request('POST','/rest/interface/wireguard/peers/add',payload)

    def get_simple_queues(self):
        return self._get("queue/simple")

    def add_simple_queue(self, name: str, target_ip: str, upload_mbps: int, download_mbps: int):
        name = self._validate_comment_name(name)
        target_ip = self._validate_lan_ipv4(target_ip, "QoS target")
        try:
            up, down = int(upload_mbps), int(download_mbps)
        except (TypeError, ValueError):
            raise ValueError("QoS rates must be integer Mbps values.") from None
        if not 1 <= up <= 1000 or not 1 <= down <= 1000:
            raise ValueError("QoS upload and download limits must be 1–1000 Mbps.")
        payload = {"name":"AHM-" + name, "target":target_ip + "/32",
                   "max-limit":f"{up}M/{down}M", "comment":"AHM-RM:QOS:" + name}
        return self._request("POST", "/rest/queue/simple/add", payload)

    def get_dhcp_leases(self):
        return self._get("ip/dhcp-server/lease")

    def add_dhcp_reservation(self, name: str, mac_address: str, address: str, server: str):
        name = self._validate_comment_name(name)
        if not isinstance(mac_address, str) or not re.fullmatch(r"(?:[0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}", mac_address):
            raise ValueError("A valid six-octet MAC address is required.")
        address = self._validate_lan_ipv4(address, "Reserved address")
        if not isinstance(server, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,31}", server):
            raise ValueError("A valid existing DHCP server name is required.")
        payload = {"mac-address":mac_address.upper(), "address":address,
                   "server":server, "comment":"AHM-RM:DHCP:" + name}
        return self._request("POST", "/rest/ip/dhcp-server/lease/add", payload)

    def connect(self, *args, **kwargs):
        return self.get_system_resource()
