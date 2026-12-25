"""Bounded HTTP transport for local router APIs. C-2026."""
from __future__ import annotations
import base64
import ipaddress
import json
import socket
import ssl
import urllib.error
import urllib.request
from typing import Any


def validate_router_host(host: str) -> str:
    value = host.strip().strip("[]")
    if not value or any(ch in value for ch in "/\\?#@") or "%" in value:
        raise ValueError("Host must be a plain hostname or IP address.")
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        try:
            records = socket.getaddrinfo(value, None, type=socket.SOCK_STREAM)
        except OSError as exc:
            raise ValueError("Router hostname could not be resolved locally.") from exc
        if not records:
            raise ValueError("Router hostname did not resolve.")
        for record in records:
            ip = ipaddress.ip_address(record[4][0].split("%")[0])
            if not (ip.is_private or ip.is_loopback or ip.is_link_local):
                raise ValueError("Only private/local router addresses are allowed.")
        return value
    if not (address.is_private or address.is_loopback or address.is_link_local):
        raise ValueError("Only private/local router addresses are allowed.")
    return value


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class SafeHTTP:
    def __init__(self, host: str, *, port: int | None = None, https: bool = True,
                 timeout: float = 5.0, verify_tls: bool = True):
        self.host = validate_router_host(host)
        self.port = port
        self.https = https
        self.timeout = max(1.0, min(float(timeout), 15.0))
        self.context = ssl.create_default_context() if verify_tls else ssl._create_unverified_context()
        handlers = [_NoRedirect()]
        if https:
            handlers.append(urllib.request.HTTPSHandler(context=self.context))
        self.opener = urllib.request.build_opener(*handlers)

    @property
    def origin(self) -> str:
        scheme = "https" if self.https else "http"
        port = f":{self.port}" if self.port else ""
        return f"{scheme}://{self.host}{port}"

    def request(self, method: str, path: str, *, headers: dict[str, str] | None = None,
                body: Any = None, basic_auth: tuple[str, str] | None = None) -> Any:
        if not path.startswith("/") or path.startswith("//") or "\\" in path:
            raise ValueError("Only absolute-path API routes are accepted.")
        if any(part == ".." for part in path.split("/")):
            raise ValueError("Path traversal is not allowed.")
        data = None if body is None else json.dumps(body).encode("utf-8")
        request_headers = {"Accept": "application/json, application/xml, text/xml"}
        if headers:
            request_headers.update(headers)
        if data is not None:
            request_headers["Content-Type"] = "application/json"
        if basic_auth:
            token = base64.b64encode(f"{basic_auth[0]}:{basic_auth[1]}".encode()).decode()
            request_headers["Authorization"] = f"Basic {token}"
        req = urllib.request.Request(self.origin + path, data=data, headers=request_headers, method=method)
        try:
            with self.opener.open(req, timeout=self.timeout) as response:
                raw = response.read(2_000_001)
                if len(raw) > 2_000_000:
                    raise ValueError("Router response exceeded the 2 MB safety limit.")
                content_type = response.headers.get("Content-Type", "").lower()
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"Router API returned HTTP {exc.code}.") from None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise RuntimeError("Could not reach the router API.") from exc
        text = raw.decode("utf-8", errors="replace")
        if "json" in content_type or text.lstrip().startswith(("{", "[")):
            try:
                return json.loads(text)
            except json.JSONDecodeError as exc:
                raise ValueError("Router returned invalid JSON.") from exc
        return text
