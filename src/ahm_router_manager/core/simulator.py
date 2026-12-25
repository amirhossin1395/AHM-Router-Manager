"""Deterministic, in-memory router simulator. Never contacts hardware."""
from __future__ import annotations
from copy import deepcopy
from datetime import datetime, timezone
from threading import RLock

MODELS = [
    {"id":"fd-i40-b1","name":"Irancell FD-i40 B1","brand":"Irancell","status":"simulated"},
    {"id":"fd-i40-b2","name":"Irancell FD-i40 B2","brand":"Irancell","status":"simulated"},
    {"id":"tf-i60-h1","name":"Irancell TF-i60 H1","brand":"Irancell","status":"simulated"},
]
DEFAULT = {
    "wifi":{"enabled":True,"ssid":"AHM-Irancell","password":"ChangeMe123!","security":"WPA2/WPA3","band":"2.4 GHz","channel":6,"hidden":False,"guest_enabled":False,"guest_ssid":"AHM-Guest","guest_password":"Guest12345","wmm":True},
    "lan":{"ip":"192.168.1.1","mask":"255.255.255.0","dhcp_enabled":True,"dhcp_start":"192.168.1.100","dhcp_end":"192.168.1.200","lease_hours":24},
    "wan":{"mode":"auto","apn":"mtnirancell","roaming":False,"network_mode":"4G/3G/2G auto","dns_mode":"automatic","dns1":"1.1.1.1","dns2":"8.8.8.8"},
    "firewall":{"enabled":True,"spi":True,"upnp":False,"dmz_enabled":False,"dmz_host":"192.168.1.100","mac_filter_enabled":False,"mac_filter_mode":"allow"},
    "parental":{"enabled":False,"blocked_sites":[]},
    "system":{"hostname":"AHM-Router","timezone":"Asia/Tehran","led_enabled":True,"auto_reboot":False,"firmware":"unknown / simulated"},
    "clients":[
      {"id":"c1","name":"Phone","ip":"192.168.1.101","mac":"02:00:00:00:00:01","connection":"Wi-Fi 2.4 GHz","rx_mb":128,"tx_mb":42,"blocked":False},
      {"id":"c2","name":"Laptop","ip":"192.168.1.102","mac":"02:00:00:00:00:02","connection":"Wi-Fi 2.4 GHz","rx_mb":842,"tx_mb":216,"blocked":False},
      {"id":"c3","name":"TV","ip":"192.168.1.103","mac":"02:00:00:00:00:03","connection":"Ethernet","rx_mb":2048,"tx_mb":17,"blocked":False}
    ],
    "metrics":{"signal_dbm":-78,"signal_quality":72,"rsrp":-98,"rsrq":-10,"sinr":12,"operator":"Irancell (simulated)","network":"4G LTE (simulated)","download_mbps":24.6,"upload_mbps":7.8,"uptime_seconds":86400,"data_used_gb":18.4,"data_limit_gb":100,"temperature_c":42},
    "sms":[{"id":"s1","from":"+989000000000","text":"پیام آزمایشی؛ این پیام واقعی نیست.","time":"2026-01-01 10:00","read":False}],
    "port_forwards":[],"logs":[]
}
class RouterSimulator:
    def __init__(self):
        self._lock=RLock()
        self._states={m["id"]:deepcopy(DEFAULT) for m in MODELS}
        for mid,s in self._states.items():
            s["logs"]=[self._log("simulator_started","Simulator initialized")]
    def _log(self, event, detail):
        return {"time":datetime.now(timezone.utc).isoformat(),"event":event,"detail":detail}
    def models(self):
        return deepcopy(MODELS)
    def state(self, model):
        with self._lock:
            if model not in self._states: raise KeyError(model)
            return deepcopy(self._states[model])
    def action(self, model, action, payload):
        with self._lock:
            if model not in self._states: raise KeyError(model)
            s=self._states[model]
            def setv(section,key):
                if key not in s[section]: raise ValueError("Unsupported setting")
                s[section][key]=payload.get("value")
            if action=="wifi.update":
                for k in ("enabled","ssid","password","security","band","channel","hidden","guest_enabled","guest_ssid","guest_password","wmm"):
                    if k in payload: s["wifi"][k]=payload[k]
                if not 1 <= int(s["wifi"]["channel"]) <= 13: raise ValueError("Channel must be 1..13")
                if len(s["wifi"]["ssid"])>32 or not s["wifi"]["ssid"]: raise ValueError("SSID must be 1-32 characters")
                if len(s["wifi"]["password"])<8: raise ValueError("Wi-Fi password must be at least 8 characters")
            elif action=="lan.update":
                for k in ("ip","mask","dhcp_enabled","dhcp_start","dhcp_end","lease_hours"):
                    if k in payload: s["lan"][k]=payload[k]
            elif action=="wan.update":
                for k in ("mode","apn","roaming","network_mode","dns_mode","dns1","dns2"):
                    if k in payload: s["wan"][k]=payload[k]
            elif action=="firewall.update":
                for k in s["firewall"]:
                    if k in payload: s["firewall"][k]=payload[k]
            elif action=="parental.update":
                for k in s["parental"]:
                    if k in payload: s["parental"][k]=payload[k]
            elif action=="system.update":
                for k in ("hostname","timezone","led_enabled","auto_reboot"):
                    if k in payload: s["system"][k]=payload[k]
            elif action=="client.block":
                client=next((c for c in s["clients"] if c["id"]==payload.get("client_id")),None)
                if client is None: raise ValueError("Client not found")
                client["blocked"]=bool(payload.get("blocked",True))
            elif action=="client.rename":
                client=next((c for c in s["clients"] if c["id"]==payload.get("client_id")),None)
                if client is None: raise ValueError("Client not found")
                client["name"]=str(payload.get("name",""))[:40]
            elif action=="port.add":
                p={"id":"pf"+str(len(s["port_forwards"])+1),"name":str(payload.get("name","Rule"))[:40],"protocol":payload.get("protocol","TCP"),"external_port":int(payload.get("external_port",0)),"internal_ip":payload.get("internal_ip","192.168.1.100"),"internal_port":int(payload.get("internal_port",0))}
                if not (1<=p["external_port"]<=65535 and 1<=p["internal_port"]<=65535): raise ValueError("Ports must be 1..65535")
                s["port_forwards"].append(p)
            elif action=="port.delete":
                s["port_forwards"]=[p for p in s["port_forwards"] if p["id"]!=payload.get("id")]
            elif action=="sms.read":
                for msg in s["sms"]:
                    if msg["id"]==payload.get("id"): msg["read"]=True
            elif action=="device.reboot":
                s["metrics"]["uptime_seconds"]=0
            elif action=="device.reset":
                self._states[model]=deepcopy(DEFAULT); s=self._states[model]
            elif action=="logs.clear":
                s["logs"]=[]
            else: raise ValueError("Unknown action")
            s["logs"].insert(0,self._log(action,"Simulator action applied (no physical router contacted)"))
            s["logs"]=s["logs"][:100]
            return {"ok":True,"simulated":True,"message":"در شبیه‌ساز اعمال شد؛ هیچ مودم واقعی تغییر نکرد."}
SIMULATOR=RouterSimulator()
