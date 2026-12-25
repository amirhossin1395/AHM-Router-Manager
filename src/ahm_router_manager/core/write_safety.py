"""In-memory short-lived single-use write plans. C-2026."""
from __future__ import annotations
import hashlib, json, secrets, threading, time

_lock = threading.Lock()
_pending = {}
_audit = []
TTL = 90

def _digest(driver, host, port, operation, payload):
    raw = json.dumps([driver, host, port, operation, payload], sort_keys=True,
                     separators=(",", ":"), ensure_ascii=True).encode()
    return hashlib.sha256(raw).hexdigest()

def issue(driver, host, port, operation, payload, before):
    token = secrets.token_urlsafe(32)
    now = time.monotonic()
    with _lock:
        for key in list(_pending):
            if _pending[key]["expires"] <= now:
                _pending.pop(key, None)
        while len(_pending) >= 256:
            _pending.pop(next(iter(_pending)))
        _pending[token] = {"driver":driver, "host":host, "port":port,
            "operation":operation, "payload":dict(payload), "before":before,
            "digest":_digest(driver,host,port,operation,payload), "expires":now+TTL}
    return token

def consume(token, driver, host, port, operation, payload):
    if not isinstance(token,str) or not 32 <= len(token) <= 128:
        raise ValueError("A valid one-time preview token is required.")
    with _lock:
        plan = _pending.pop(token, None)
    if plan is None or plan["expires"] <= time.monotonic():
        raise ValueError("Preview token is invalid, expired, or already used.")
    expected = _digest(driver,host,port,operation,payload)
    if not secrets.compare_digest(expected, plan["digest"]):
        raise ValueError("Target or proposed settings differ from preview. Preview again.")
    return plan

def record(driver, operation, host, outcome):
    # No credentials, request bodies, passwords, API keys, or preview tokens.
    with _lock:
        _audit.append({"time":int(time.time()),"driver":driver,
            "operation":operation,"target":host,"outcome":outcome})
        del _audit[:-500]

def events():
    with _lock:
        return [dict(x) for x in _audit]
