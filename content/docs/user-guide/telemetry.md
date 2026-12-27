+++
title = "Time series data"
description = "What telemetry is in SENTIENT IIoT, how it arrives, where you see it and how to read or delete it."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
**Telemetry**, or time series data, is everything that changes over time: a temperature, a pressure, a counter, a state. Each value is stored with the time it was measured, under a **key**, for a device or another entity.

## A value

| Part | Example |
|---|---|
| Key | `temperature` |
| Value | a number `21.5`, a text `"auto"`, true or false, or JSON |
| Time | in milliseconds, set by the device or by the server on arrival |

Key names are case sensitive: `Temperature` and `temperature` are two keys. Choose short names without spaces.

## How it arrives

- From a machine through [SENTIENT Gateway](/docs/iot-gateway/).
- From a device over [MQTT, HTTP or CoAP](/docs/reference/protocols/).
- From another system through an [integration](/docs/user-guide/integrations/) or the [REST API](/docs/reference/rest-api/).
- Computed by a [calculated field](/docs/user-guide/calculated-fields/).

Every incoming value passes the [rule chain](/docs/user-guide/rule-engine-2-0/overview/) of its device, which saves it.

## Where you see it

Open a device, asset or other entity and its tab **Latest telemetry**: every key with its newest value and the time of the last update. Values change live. From there you can put a key on a dashboard with **Show on widget**, add a value by hand, or delete keys.

For history, use a chart or a table on a [dashboard](/docs/user-guide/dashboards/) with a time window.

## Read it with a program

```bash
# keys of a device
curl -H "X-Authorization: Bearer $TOKEN" \
  http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/keys/timeseries

# newest values
curl -H "X-Authorization: Bearer $TOKEN" \
  "http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/values/timeseries?keys=temperature,pressure"

# history
curl -H "X-Authorization: Bearer $TOKEN" \
  "http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/values/timeseries?keys=temperature&startTs=1798400000000&endTs=1798404000000&limit=100"
```

```json
{"data": {"temperature": [{"ts": 1798404412270, "value": 21.5}, {"ts": 1798404352273, "value": 20.1}]}}
```

History comes newest first. For values per interval, add `interval` in milliseconds and `agg` (`AVG`, `MIN`, `MAX`, `SUM`, `COUNT`). A dashboard or program that must follow values live uses the WebSocket API in place of asking again and again.

## Write it with a program

```bash
curl -X POST -H "X-Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"flow": 12.5}' \
  http://localhost:8080/api/plugins/telemetry/DEVICE/<device id>/timeseries/ANY
```

## How long it is kept

By default, values are kept without limit. A time to live can be set for a whole tenant in the [tenant profile](/docs/user-guide/tenant-profiles/), or for chosen messages in the **save time series** node of the rule chain.

## Delete it

On the **Latest telemetry** tab, select keys and delete them. The **Delete strategy** says what goes: **Delete all data**, **Delete all data except latest value**, **Delete latest value**, or **Delete all data for time period**.

## Related

- [Attributes](/docs/user-guide/attributes/)
- [Calculated fields](/docs/user-guide/calculated-fields/)
