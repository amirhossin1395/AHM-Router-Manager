"""Generic in-memory router simulator. It never contacts physical hardware."""
from __future__ import annotations
from copy import deepcopy
from datetime import datetime, timezone
from threading import RLock
from ahm_router_manager.core.catalog import get_catalog

SPECIAL = {"fd-i40-b1", "fd-i40-b2", "tf-i60-h1"}
DEFAULT = {
 "wifi":{"enabled":True,"ssid":"AHM-Network","password":"ChangeMe123!","security":"WPA2/WPA3","band":"2.4 + 5 GHz","channel":6,"hidden":False,"guest_enabled":False,"guest_ssid":"AHM-Guest","guest_password":"Guest12345","wmm":True},
 "lan":{"ip":"192.168.1.1","mask":"255.255.255.0","dhcp_enabled":True,"dhcp_start":"192.168.1.100","dhcp_end":"192.168.1.200","lease_hours":24},
 "wan":{"mode":"auto","apn":"internet","roaming":False,"network_mode":"automatic","dns_mode":"automatic","dns1":"1.1.1.1","dns2":"8.8.8.8"},
 "firewall":{"enabled":True,"spi":True,"upnp":False,"dmz_enabled":False,"dmz_host":"192.168.1.100","mac_filter_enabled":False,"mac_filter_mode":"allow"},
 "parental":{"enabled":False,"blocked_sites":[]},
 "system":{"hostname":"AHM-Router","timezone":"Asia/Tehran","led_enabled":True,"auto_reboot":False,"firmware":"unknown / simulated"},
 "qos":{"enabled":False,"mode":"smart","download_limit_mbps":100,"upload_limit_mbps":20,"rules":[]},
 "vpn":{"client_enabled":False,"server_enabled":False,"protocol":"WireGuard","endpoint":"","status":"not-configured"},
 "ipv6":{"enabled":False,"mode":"auto","prefix":"unknown"},
 "dns":{"mode":"automatic","primary":"1.1.1.1","secondary":"8.8.8.8","secure_dns":False,"filtering":False},
 "mesh":{"enabled":False,"role":"standalone","nodes":[]},
 "security":{"remote_admin":False,"wps":False,"upnp_exposure":False,"admin_password_review":"not-checked","last_scan":"not-run"},
 "multiwan":{"enabled":False,"mode":"failover","secondary":"not-configured"},
 "automation":{"scheduled_reboot":False,"reboot_day":"Sunday","reboot_time":"04:00","rules":[]},
 "monitoring":{"alerts_enabled":False,"retention_days":7},
 "clients":[
  {"id":"c1","name":"Phone","ip":"192.168.1.101","mac":"02:00:00:00:00:01","connection":"Wi-Fi","rx_mb":128,"tx_mb":42,"blocked":False},
  {"id":"c2","name":"Laptop","ip":"192.168.1.102","mac":"02:00:00:00:00:02","connection":"Wi-Fi","rx_mb":842,"tx_mb":216,"blocked":False},
  {"id":"c3","name":"TV","ip":"192.168.1.103","mac":"02:00:00:00:00:03","connection":"Ethernet","rx_mb":2048,"tx_mb":17,"blocked":False}],
 "metrics":{"signal_dbm":-78,"signal_quality":72,"rsrp":-98,"rsrq":-10,"sinr":12,"operator":"Synthetic operator","network":"Synthetic WAN","download_mbps":24.6,"upload_mbps":7.8,"uptime_seconds":86400,"data_used_gb":18.4,"data_limit_gb":100,"temperature_c":42},
 "sms":[{"id":"s1","from":"SIMULATED","text":"Synthetic test message; not a real SMS.","time":"2026-01-01 10:00","read":False}],
 "port_forwards":[],"logs":[],"last_diagnostic":None,"backup":None
}
UPDATABLE = {
 "wifi":("enabled","ssid","password","security","band","channel","hidden","guest_enabled","guest_ssid","guest_password","wmm"),
 "lan":("ip","mask","dhcp_enabled","dhcp_start","dhcp_end","lease_hours"),
 "wan":("mode","apn","roaming","network_mode","dns_mode","dns1","dns2"),
 "firewall":("enabled","spi","upnp","dmz_enabled","dmz_host","mac_filter_enabled","mac_filter_mode"),
 "parental":("enabled","blocked_sites"),
 "system":("hostname","timezone","led_enabled","auto_reboot"),
 "qos":("enabled","mode","download_limit_mbps","upload_limit_mbps","rules"),
 "vpn":("client_enabled","server_enabled","protocol","endpoint"),
 "ipv6":("enabled","mode","prefix"),
 "dns":("mode","primary","secondary","secure_dns","filtering"),
 "mesh":("enabled","role","nodes"),
 "security":("remote_admin","wps","upnp_exposure"),
 "multiwan":("enabled","mode","secondary"),
 "automation":("scheduled_reboot","reboot_day","reboot_time","rules"),
 "monitoring":("alerts_enabled","retention_days"),
}
class RouterSimulator:
 def __init__(self):
  self._lock=RLock(); self._states={}
  for item in get_catalog():
   mid=item["id"]; state=deepcopy(DEFAULT)
   state["device"]={"id":mid,"brand":item["brand"],"model":item["model"],"profile":"dedicated-irancell-simulator" if mid in SPECIAL else "generic-simulator","hardware_verified":False}
   state["metrics"]["operator"]=item["brand"]+" (synthetic)"
   state["metrics"]["network"]="Generic simulated profile"
   state["logs"]=[self._log("simulator_started","Generic simulation initialized; no hardware contacted")]
   self._states[mid]=state
 def _log(self,event,detail):
  return {"time":datetime.now(timezone.utc).isoformat(),"event":event,"detail":detail}
 def models(self):
  return [{"id":x["id"],"name":x["brand"]+" "+x["model"],"brand":x["brand"],"model":x["model"],"status":"simulated-dedicated" if x["id"] in SPECIAL else "simulated-generic","hardware_verified":False} for x in get_catalog()]
 def state(self,model):
  with self._lock:
   if model not in self._states: raise KeyError(model)
   return deepcopy(self._states[model])
 def action(self,model,action,payload):
  with self._lock:
   if model not in self._states: raise KeyError(model)
   s=self._states[model]; result={}
   if action.endswith(".update"):
    section=action[:-7]
    if section not in UPDATABLE: raise ValueError("Unsupported simulator section")
    for key,value in payload.items():
     if key not in UPDATABLE[section]: raise ValueError("Unsupported setting: "+key)
     s[section][key]=value
    if section=="wifi":
     if not 1<=int(s["wifi"]["channel"])<=196: raise ValueError("Invalid Wi-Fi channel")
     if not 1<=len(s["wifi"]["ssid"])<=32: raise ValueError("SSID must be 1-32 characters")
     if len(s["wifi"]["password"])<8: raise ValueError("Wi-Fi password must be at least 8 characters")
    if section=="qos":
     if int(s["qos"]["download_limit_mbps"])<0 or int(s["qos"]["upload_limit_mbps"])<0: raise ValueError("QoS limits cannot be negative")
    if section=="monitoring" and not 1<=int(s["monitoring"]["retention_days"])<=365: raise ValueError("Retention must be 1-365 days")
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
    if p["protocol"] not in ("TCP","UDP","TCP/UDP"): raise ValueError("Invalid protocol")
    s["port_forwards"].append(p)
   elif action=="port.delete": s["port_forwards"]=[p for p in s["port_forwards"] if p["id"]!=payload.get("id")]
   elif action=="sms.read":
    for msg in s["sms"]:
     if msg["id"]==payload.get("id"): msg["read"]=True
   elif action=="device.reboot": s["metrics"]["uptime_seconds"]=0
   elif action=="device.reset":
    device=deepcopy(s["device"]); self._states[model]=deepcopy(DEFAULT); s=self._states[model]; s["device"]=device
   elif action=="logs.clear": s["logs"]=[]
   elif action=="diagnostics.run":
    s["last_diagnostic"]={"target":"gateway (synthetic)","ping_ms":2.4,"packet_loss_percent":0,"dns_resolution_ms":8.1,"route":["local gateway","synthetic upstream"],"result":"simulated"}
    result["diagnostic"]=deepcopy(s["last_diagnostic"])
   elif action=="security.scan":
    s["security"]["last_scan"]="simulated"; result["findings"]=["WPS review recommended","Remote administration is disabled in this profile","Change default credentials on real hardware"]
   elif action=="backup.create":
    s["backup"]={"created_at":datetime.now(timezone.utc).isoformat(),"type":"in-memory simulator snapshot","model":model,"state":deepcopy(s)}
    result["backup"]={"created_at":s["backup"]["created_at"],"type":s["backup"]["type"]}
   else: raise ValueError("Unknown action")
   s["logs"].insert(0,self._log(action,"Simulator-only operation; physical hardware was not contacted"))
   s["logs"]=s["logs"][:200]
   return {"ok":True,"simulated":True,"hardware_contacted":False,"message":"Applied to local simulator only.",**result}
SIMULATOR=RouterSimulator()
