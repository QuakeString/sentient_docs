#!/usr/bin/env python3
# Copyright © 2016-2025 The SENTIENT Authors
"""Create the demo plant that every documentation screenshot shows.

  python3 tools/screenshots/seed.py --url http://localhost:8080 \
      --user tenant-admin@example:PASSWORD [--hours 24]

It works in the tenant of the given tenant administrator and creates no
tenant and no user: a test instance keeps its own logins. Idempotent:
existing devices and assets are reused; telemetry history is written again
for the last --hours (default 24) so charts are never empty. The login comes
from --user or ST_DOCS_USER ("email:password"); never commit it.
"""
import argparse, json, math, os, random, sys, time, urllib.error, urllib.request, uuid


# name, type, label, telemetry generators {key: (base, amplitude, noise)}
DEVICES = [
    ("Feed pump P-101", "Pump", "Boiler house", {"flow": (42, 6, 0.8), "pressure": (6.2, 0.4, 0.05), "motorCurrent": (18, 2, 0.3), "vibration": (2.1, 0.6, 0.15)}),
    ("Feed pump P-102", "Pump", "Boiler house", {"flow": (40, 5, 0.8), "pressure": (6.0, 0.3, 0.05), "motorCurrent": (17, 2, 0.3), "vibration": (3.4, 0.9, 0.2)}),
    ("Belt conveyor BC-1", "Conveyor", "Packing line", {"speed": (1.6, 0.2, 0.02), "load": (62, 18, 2), "motorCurrent": (24, 4, 0.5)}),
    ("Air compressor C-201", "Compressor", "Utilities", {"pressure": (7.4, 0.3, 0.04), "temperature": (71, 5, 0.6), "power": (55, 9, 1.2)}),
    ("Cooling tower CT-1", "Cooling tower", "Utilities", {"waterTemperature": (29, 3, 0.3), "fanSpeed": (1180, 120, 10)}),
    ("Energy meter EM-1", "Energy meter", "Main incomer", {"activePower": (410, 70, 6), "voltage": (415, 4, 0.8), "powerFactor": (0.93, 0.02, 0.003)}),
    ("Tank level LT-301", "Level sensor", "Tank farm", {"level": (68, 15, 0.4), "temperature": (34, 2, 0.2)}),
]
ASSETS = [("Plant", "Site"), ("Boiler house", "Area"), ("Packing line", "Area"), ("Utilities", "Area"), ("Tank farm", "Area"), ("Main incomer", "Area")]
ATTRIBUTES = {"Pump": {"ratedFlow": 50, "maker": "KSB", "commissioned": "2021-03-14"},
              "Compressor": {"ratedPressure": 8, "maker": "Atlas Copco"}}
GATEWAY = "Plant gateway GW-1"
DASHBOARDS = ["Boiler house overview", "Utilities energy", "Packing line OEE", "Plant map and tables"]
POSITIONS = {"Feed pump P-101": (22.5726, 88.3639), "Feed pump P-102": (22.5731, 88.3652), "Air compressor C-201": (22.5718, 88.3661), "Tank level LT-301": (22.5709, 88.3642)}
ALARMS = [("Feed pump P-102", "High vibration", "MAJOR"), ("Air compressor C-201", "High temperature", "WARNING"),
          ("Tank level LT-301", "Level low", "MINOR")]


class Api:
    def __init__(self, url):
        self.url, self.token = url.rstrip("/"), None

    def call(self, method, path, body=None, ok404=False):
        data = None if body is None else json.dumps(body).encode()
        req = urllib.request.Request(self.url + path, data=data, method=method)
        req.add_header("Content-Type", "application/json")
        if self.token:
            req.add_header("X-Authorization", "Bearer " + self.token)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
                return json.loads(raw) if raw.strip() else None
        except urllib.error.HTTPError as e:
            if ok404 and e.code == 404:
                return None
            sys.exit(f"{method} {path} -> {e.code} {e.read()[:300].decode(errors='replace')}")

    def login(self, user, pw):
        self.token = self.call("POST", "/api/auth/login", {"username": user, "password": pw})["token"]

    def can_login(self, user, pw):
        req = urllib.request.Request(self.url + "/api/auth/login", data=json.dumps({"username": user, "password": pw}).encode(),
                                     method="POST", headers={"Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=30).read()
            return True
        except urllib.error.HTTPError:
            return False


def dash_widget(api, fqn, title, pos, sources, ktype="timeseries", extra=None, settings=None):
    """A widget built from the type's own default config. sources: [(alias id, label prefix, keys)]."""
    desc = api.call("GET", "/api/widgetType?fqn=" + fqn)["descriptor"]
    cfg = json.loads(desc["defaultConfig"]) if isinstance(desc["defaultConfig"], str) else dict(desc["defaultConfig"])
    colors = ["#26A69A", "#EF6C00", "#1565C0", "#AD1457"]  # readable on light and dark
    n = 0
    cfg["datasources"] = []
    for alias, prefix, keys in sources:
        data_keys = []
        for key in keys:
            data_keys.append({"name": key, "type": ktype, "label": (prefix + " " + key).strip(), "color": colors[n % 4], "settings": {}})
            n += 1
        cfg["datasources"].append({"type": "entity", "name": "", "entityAliasId": alias, "filterId": None, "dataKeys": data_keys})
    cfg.update({"title": title, "useDashboardTimewindow": True}, **(extra or {}))
    cfg["settings"].update(settings or {})
    wid = str(uuid.uuid5(uuid.NAMESPACE_URL, fqn + title))
    row, col, sx, sy = pos
    return wid, {"id": wid, "typeFullFqn": fqn, "type": desc["type"], "isSystemType": True, "sizeX": sx, "sizeY": sy, "row": row, "col": col, "config": cfg}


def overview_config(api, title, devices):
    """Live cards and 24-hour charts for the two feed pumps."""
    aliases = {}
    for name in devices:
        aid = str(uuid.uuid5(uuid.NAMESPACE_URL, "alias" + name))
        dev = api.call("GET", "/api/tenant/devices?deviceName=" + urllib.request.quote(name))
        aliases[aid] = {"id": aid, "alias": name, "filter": {"type": "singleEntity", "singleEntity": dev["id"]}, "resolveMultiple": False}
    a, b = list(aliases)[:2]
    def card(title, pos, alias, key, units, icon):
        wid, w = dash_widget(api, "system.cards.value_card", title, pos, [(alias, "", [key])],
                             extra={"showTitle": False, "units": units, "decimals": 1},
                             settings={"icon": icon, "showDate": False})
        w["config"]["datasources"][0]["dataKeys"][0]["label"] = title
        return wid, w

    def chart(title, pos, key, units):
        return dash_widget(api, "system.time_series_chart", title, pos, [(a, "P-101", [key]), (b, "P-102", [key])],
                           extra={"showTitle": True, "units": units}, settings={"legendLabelColor": "#7F8C8D"})

    widgets = dict([
        card("P-101 flow", (0, 0, 6, 3), a, "flow", "m³/h", "water_drop"),
        card("P-101 pressure", (0, 6, 6, 3), a, "pressure", "bar", "speed"),
        card("P-102 flow", (0, 12, 6, 3), b, "flow", "m³/h", "water_drop"),
        card("P-102 vibration", (0, 18, 6, 3), b, "vibration", "mm/s", "vibration"),
        chart("Flow, last 24 hours", (3, 0, 12, 9), "flow", "m³/h"),
        chart("Motor current, last 24 hours", (3, 12, 12, 9), "motorCurrent", "A"),
    ])
    layout = {w: {k: v[k] for k in ("sizeX", "sizeY", "row", "col")} for w, v in widgets.items()}
    return {"widgets": widgets, "entityAliases": aliases, "filters": {}, "settings": {},
            "states": {"default": {"name": title, "root": True, "layouts": {"main": {"widgets": layout, "gridSettings": {"columns": 24, "margin": 8, "outerMargin": True, "backgroundColor": "#eeeeee"}}}}},
            "timewindow": {"selectedTab": 0, "realtime": {"realtimeType": 0, "timewindowMs": 86_400_000, "interval": 300_000},
                           "aggregation": {"type": "NONE", "limit": 2000}}}


def map_config(api, title):
    """A map, an entities table and a Markdown card, for the pictures of their settings."""
    pumps, plant = (str(uuid.uuid5(uuid.NAMESPACE_URL, "alias" + n)) for n in ("Pumps", "Machines"))
    aliases = {
        pumps: {"id": pumps, "alias": "Pumps", "filter": {"type": "deviceType", "deviceTypes": ["Pump"], "deviceNameFilter": "", "resolveMultiple": True}},
        plant: {"id": plant, "alias": "Machines", "filter": {"type": "entityName", "entityType": "DEVICE", "entityNameFilter": "", "resolveMultiple": True}},
    }
    marker = {"dsType": "entity", "dsEntityAliasId": plant, "dsFilterId": None, "additionalDataKeys": [],
              "xKey": {"name": "latitude", "label": "latitude", "type": "attribute"}, "yKey": {"name": "longitude", "label": "longitude", "type": "attribute"}}
    mid, m = dash_widget(api, "system.map", "Machines on the site", (0, 0, 12, 10), [])
    first = dict((m["config"]["settings"].get("markers") or [{}])[0])
    m["config"]["settings"]["markers"] = [{**first, **marker}]
    tid, t = dash_widget(api, "system.cards.entities_table", "Pumps", (0, 12, 12, 6), [(pumps, "", ["flow", "pressure", "vibration"])],
                         settings={"entitiesTitle": "Pumps", "displayEntityName": True})
    for k, label in zip(t["config"]["datasources"][0]["dataKeys"], ("Flow", "Pressure", "Vibration")):
        k["label"] = label
    cid, c = dash_widget(api, "system.cards.markdown_card", "Pump note", (6, 12, 12, 4), [(pumps, "", ["flow"])],
                         settings={"markdownTextPattern": "### ${entityName}\n - **Flow**: ${flow:1} m³/h\n - **Area**: Boiler house"})
    widgets = {mid: m, tid: t, cid: c}
    layout = {w: {k: v[k] for k in ("sizeX", "sizeY", "row", "col")} for w, v in widgets.items()}
    return {"widgets": widgets, "entityAliases": aliases, "filters": {}, "settings": {},
            "states": {"default": {"name": title, "root": True, "layouts": {"main": {"widgets": layout, "gridSettings": {"columns": 24, "margin": 8, "outerMargin": True, "backgroundColor": "#eeeeee"}}}}},
            "timewindow": {"selectedTab": 0, "realtime": {"realtimeType": 0, "timewindowMs": 86_400_000, "interval": 300_000}, "aggregation": {"type": "NONE", "limit": 2000}}}


def find(items, name):
    return next((x for x in items if x.get("name") == name or x.get("title") == name or x.get("email") == name), None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=os.environ.get("ST_DOCS_URL", "http://localhost:8080"))
    ap.add_argument("--user", default=os.environ.get("ST_DOCS_USER", ""))
    ap.add_argument("--hours", type=int, default=24)
    a = ap.parse_args()
    if ":" not in a.user:
        sys.exit("give a tenant administrator of the test instance as --user email:password or ST_DOCS_USER")
    api = Api(a.url)
    api.login(*a.user.split(":", 1))

    assets = {}
    for name, typ in ASSETS:
        got = api.call("GET", "/api/tenant/assets?assetName=" + urllib.request.quote(name), ok404=True)
        assets[name] = got or api.call("POST", "/api/asset", {"name": name, "type": typ})
    for name, _ in ASSETS[1:]:
        api.call("POST", "/api/relation", {"from": assets["Plant"]["id"], "to": assets[name]["id"], "type": "Contains", "typeGroup": "COMMON"})

    now = int(time.time() * 1000)
    rnd = random.Random(7)
    for name, typ, area, gens in DEVICES:
        dev = api.call("GET", "/api/tenant/devices?deviceName=" + urllib.request.quote(name), ok404=True) \
            or api.call("POST", "/api/device", {"name": name, "type": typ, "label": area})
        api.call("POST", "/api/relation", {"from": assets[area]["id"], "to": dev["id"], "type": "Contains", "typeGroup": "COMMON"})
        if typ in ATTRIBUTES:
            api.call("POST", f"/api/plugins/telemetry/DEVICE/{dev['id']['id']}/attributes/SERVER_SCOPE", ATTRIBUTES[typ])
        token = api.call("GET", f"/api/device/{dev['id']['id']}/credentials")["credentialsId"]
        points = []
        step = 5 * 60 * 1000
        for i in range(a.hours * 12, -1, -1):
            ts = now - i * step
            phase = 2 * math.pi * (ts % 86_400_000) / 86_400_000
            vals = {k: round(b + amp * math.sin(phase - 1.2) + rnd.gauss(0, n), 3) for k, (b, amp, n) in gens.items()}
            points.append({"ts": ts, "values": vals})
        for j in range(0, len(points), 100):
            req = urllib.request.Request(f"{api.url}/api/v1/{token}/telemetry", data=json.dumps(points[j:j + 100]).encode(),
                                         method="POST", headers={"Content-Type": "application/json"})
            urllib.request.urlopen(req, timeout=30).read()
        print(f"  {name}: {len(points)} points")

    # A gateway, so the Gateways page is not empty.
    if not api.call("GET", "/api/tenant/devices?deviceName=" + urllib.request.quote(GATEWAY), ok404=True):
        api.call("POST", "/api/device", {"name": GATEWAY, "type": "Gateway", "label": "Control room",
                                         "additionalInfo": {"gateway": True, "description": "Modbus and OPC UA"}})

    # Dashboards (empty layouts; their names fill the list).
    have = {d["title"] for d in api.call("GET", "/api/tenant/dashboards?pageSize=100&page=0")["data"]}
    for title in DASHBOARDS:
        if title not in have:
            api.call("POST", "/api/dashboard", {"title": title, "configuration": {}})
    # Boiler house overview shows real widgets; the others stay empty (an empty dashboard opens in edit mode).
    listed = api.call("GET", "/api/tenant/dashboards?pageSize=100&page=0&textSearch=" + urllib.request.quote(DASHBOARDS[0]))["data"]
    board = api.call("GET", "/api/dashboard/" + find(listed, DASHBOARDS[0])["id"]["id"])
    if not (board.get("configuration") or {}).get("widgets"):
        board["configuration"] = overview_config(api, DASHBOARDS[0], ["Feed pump P-101", "Feed pump P-102"])
        api.call("POST", "/api/dashboard", board)

    for name, (lat, lon) in POSITIONS.items():
        dev = api.call("GET", "/api/tenant/devices?deviceName=" + urllib.request.quote(name))
        api.call("POST", f"/api/plugins/telemetry/DEVICE/{dev['id']['id']}/attributes/SERVER_SCOPE", {"latitude": lat, "longitude": lon})
    listed = api.call("GET", "/api/tenant/dashboards?pageSize=100&page=0&textSearch=" + urllib.request.quote(DASHBOARDS[3]))["data"]
    board = api.call("GET", "/api/dashboard/" + find(listed, DASHBOARDS[3])["id"]["id"])
    if not (board.get("configuration") or {}).get("widgets"):
        board["configuration"] = map_config(api, DASHBOARDS[3])
        api.call("POST", "/api/dashboard", board)

    # A calculated field on each pump: flow per amp of motor current.
    for name, typ, _, _ in DEVICES:
        if typ != "Pump":
            continue
        dev = api.call("GET", "/api/tenant/devices?deviceName=" + urllib.request.quote(name))
        listed = api.call("GET", f"/api/DEVICE/{dev['id']['id']}/calculatedFields?pageSize=50&page=0", ok404=True) or {}
        cf_name = "Flow per amp " + name.split()[-1]  # names are unique across the tenant
        if any(f.get("name") == cf_name for f in listed.get("data", [])):
            continue
        api.call("POST", "/api/calculatedField", {
            "entityId": dev["id"], "type": "SIMPLE", "name": cf_name, "configurationVersion": 1,
            "configuration": {"type": "SIMPLE",
                              "arguments": {"flow": {"refEntityKey": {"key": "flow", "type": "TS_LATEST"}},
                                            "current": {"refEntityKey": {"key": "motorCurrent", "type": "TS_LATEST"}}},
                              "expression": "flow / current",
                              "output": {"type": "TIME_SERIES", "name": "flowPerAmp", "decimalsByDefault": 2}}})

    # An alarm rule on the Pump profile, so the alarm rules page is not empty.
    pump = api.call("GET", "/api/tenant/devices?deviceName=" + urllib.request.quote("Feed pump P-101"))
    prof = pump["deviceProfileId"]
    listed = api.call("GET", f"/api/DEVICE_PROFILE/{prof['id']}/calculatedFields?pageSize=50&page=0&type=ALARM", ok404=True) or {}
    if not any(f.get("name") == "High bearing vibration" for f in listed.get("data", [])):
        def numeric(arg, op, value=None, dyn=None):
            v = {"staticValue": value} if dyn is None else {"dynamicValueArgument": dyn}
            return {"type": "SIMPLE", "operation": "AND", "filters": [
                {"argument": arg, "valueType": "NUMERIC", "operation": "AND",
                 "predicates": [{"type": "NUMERIC", "operation": op, "value": v}]}]}
        api.call("POST", "/api/calculatedField", {
            "entityId": prof, "type": "ALARM", "name": "High bearing vibration", "configurationVersion": 1,
            "configuration": {
                "type": "ALARM",
                "arguments": {"vibration": {"refEntityKey": {"key": "vibration", "type": "TS_LATEST"}},
                              "maxVibration": {"refEntityKey": {"key": "maxVibration", "type": "ATTRIBUTE", "scope": "SERVER_SCOPE"},
                                               "defaultValue": "4.5"}},
                "createRules": {
                    "MAJOR": {"condition": {"type": "DURATION", "expression": numeric("vibration", "GREATER", dyn="maxVibration"),
                                            "unit": "MINUTES", "value": {"staticValue": 2}},
                              "alarmDetails": "Vibration ${vibration} mm/s, limit ${maxVibration} mm/s. Check the bearings."},
                    "CRITICAL": {"condition": {"type": "SIMPLE",
                                               "expression": {"type": "RHAI", "expression": "vibration > maxVibration + 2.5"}}}},
                "clearRule": {"condition": {"type": "SIMPLE",
                                            "expression": {"type": "RHAI", "expression": "vibration <= maxVibration - 0.5"}}},
                "propagate": True, "propagateToOwner": False, "propagateToTenant": False}})

    for dname, atype, sev in ALARMS:
        dev = api.call("GET", "/api/tenant/devices?deviceName=" + urllib.request.quote(dname))
        active = api.call("GET", f"/api/alarm/DEVICE/{dev['id']['id']}?searchStatus=ACTIVE&pageSize=50&page=0")["data"]
        if any(x.get("type") == atype for x in active):
            continue
        api.call("POST", "/api/alarm", {"originator": dev["id"], "type": atype, "severity": sev,
                                         "details": {"source": "docs demo"}})
    print("Demo plant ready")


if __name__ == "__main__":
    main()
