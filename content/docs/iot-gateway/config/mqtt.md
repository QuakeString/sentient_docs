+++
title = "MQTT connector"
description = "Let SENTIENT Gateway subscribe to an MQTT broker and turn its messages into devices, telemetry and attributes."
aliases = ["/docs/iot-gateway/mqtt/", "/docs/iot-gateway/resources/mqtt-gui-extension-configuration.json"]

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
{{ video(n="2.7") }}

The **MQTT** connector connects the gateway to an MQTT broker at the site, for example the broker of a machine line or of a sensor network. The gateway subscribes to topics, reads each message and sends the values to SENTIENT IIoT as devices.

A sensor that can send in the SENTIENT IIoT format needs no gateway. It connects directly; see [How to connect your device](/docs/reference/protocols/).

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **MQTT** as type and give it a name.

## Connection to broker

| Setting | Meaning |
|---|---|
| **Host**, **Port** | Address of the broker. 1883, or 8883 with TLS |
| **MQTT version** | The version the broker speaks |
| **Client ID** | Name of the gateway at the broker. **Generate Client ID** makes one |
| Security | **Anonymous**, **Username and Password**, or certificate files. Paths are on the gateway machine |

## Data mapping

A mapping says: for messages on these topics, this is the device and these are its values. Click **Add mapping**.

| Setting | Meaning |
|---|---|
| **Topic filter** | The topics to read. `+` stands for one level, `#` for all further levels: `plant/+/state` |
| **QoS** | 0 at most once, 1 at least once, 2 exactly once |
| **Payload type** | **JSON** or **Bytes**. **Custom** converter classes are not loaded by this gateway; the built-in converter runs instead |
| **Name**, **Profile name** | Device name and device profile. Each comes from the **Message**, from the **Topic**, or is a **Constant** |
| **Time series**, **Attributes** | The values to take from the message |

### Where a value comes from

For JSON, write a path into the message between `${` and `}`.

A message on `plant/line1/pump7/state`:

```json
{"serial": "P-0007", "rpm": 1480, "bearing": {"temp": 61.2}}
```

| Field | Source | Value | Result |
|---|---|---|---|
| **Name** | Message | `Pump ${serial}` | `Pump P-0007` |
| **Name** | Topic | `(?<=plant/line1/)(.*?)(?=/state)` | `pump7` |
| **Profile name** | Constant | `Pump` | `Pump` |
| Key `speed` | | `${rpm}` | `1480` |
| Key `bearingTemperature` | | `${bearing.temp}` | `61.2` |

A device name from the topic is a regular expression: the part of the topic it matches is the name.

For **Bytes**, each key reads a slice of the message, for example `[0:4]` for the first four bytes.

## Requests mapping

These are optional. They let devices behind the broker use more of SENTIENT IIoT.

| Request type | Use |
|---|---|
| **Connect request**, **Disconnect request** | A message on this topic marks the device as connected or disconnected |
| **Attribute request** | A device asks for the value of a shared attribute; the gateway answers on the response topic |
| **Attribute update** | A changed shared attribute is published to a topic. **Device name filter** and **Attribute filter** choose which |
| **RPC command** | A command from a dashboard is published to a topic. **With response** waits for the answer on the response topic, up to the **Response timeout** |

## Workers settings

| Setting | Meaning |
|---|---|
| **Max number of workers** | How many messages are converted at the same time |
| **Max messages queue per worker** | How many messages may wait for each worker |

Raise them only for a broker with very many messages.

## When something is wrong

| What you see | What to do |
|---|---|
| The connector does not connect | Check address, port, user name and password, and whether the broker wants TLS |
| It connects, but no device appears | The topic filter matches nothing, or the name expression finds nothing in the message. Check the gateway log |
| A device appears, some keys are missing | The path of the key is not in every message |
| Two gateways, half the messages each | Both use the same client ID. Give each its own |

## Related

- [Key sheets](/docs/iot-gateway/key-sheets/)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
