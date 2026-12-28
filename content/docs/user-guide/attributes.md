+++
title = "Attributes"
description = "Facts about an entity that are not a time series: serial number, location, limits and settings. The three scopes and how to use them."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
An **attribute** is a fact about a device, an asset or another entity that you need as it is now, not as a history: a serial number, a location, a limit, a setting. Each attribute has a key and a value, and remembers when it was last changed.

## Three scopes

| Scope | Who writes it | Who reads it | Use for |
|---|---|---|---|
| **Server attributes** | You, a rule or a program | Only the server side | Facts about the entity the device need not know: location, owner, limits for alarms |
| **Shared attributes** | You, a rule or a program | The device too | Settings you send to the device: interval, set point, target firmware |
| **Client attributes** | The device | The server side | What the device reports about itself: firmware version, serial number, model |

Shared and client attributes exist only for devices. Assets, customers, users and other entities have server attributes.

## Where you see them

Open the entity and its tab **Attributes**, and choose the scope at the top. There you add, change and delete server and shared attributes. Client attributes are read-only there: only the device changes them.

## A setting for a device

1. On the device's **Attributes** tab, choose **Shared attributes** and click **Add attribute**: key `interval`, value `30`.
2. A device that is connected over MQTT and subscribed to `v1/devices/me/attributes` gets `{"interval": 30}` at once.
3. A device that was offline asks for its shared attributes when it connects. See the [MQTT device API](/docs/reference/mqtt-api/#read-attributes).

## Where attributes are used

- In [alarm rules](/docs/user-guide/alarm-rules/): compare a value with a limit stored as an attribute, so that each device has its own limit.
- In [calculated fields](/docs/user-guide/calculated-fields/) as arguments.
- On [dashboards](/docs/user-guide/dashboards/): in tables, cards and filters, and to change them with input widgets.
- In the search: find entities by an attribute value with a dashboard filter.

## With a program

```bash
# read the shared attributes of a device
curl -H "X-Authorization: Bearer $TOKEN" \
  http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/values/attributes/SHARED_SCOPE

# set server attributes
curl -X POST -H "X-Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"location": "Hall 2", "limit": 80}' \
  http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/attributes/SERVER_SCOPE
```

```json
[{"key": "interval", "value": 30, "lastUpdateTs": 1798404418958}]
```

The scopes are `SERVER_SCOPE`, `SHARED_SCOPE` and `CLIENT_SCOPE`.

## Good to know

- An attribute keeps no history. For a value whose past you want to see, use [telemetry](/docs/user-guide/telemetry/).
- Some server attributes are written by SENTIENT IIoT itself, such as `active` and `lastActivityTime`. See [Device connection state](/docs/user-guide/device-connectivity-status/).
