+++
title = "Data converters"
description = "Write the decoder that turns an integration's message into devices, telemetry and attributes, and the encoder for downlinks. In Rhai or JavaScript."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A data converter is a script that belongs to an integration. Open **Integration center > Data converters** to see them, or create one in the **Add integration** dialog.

![The list of data converters](/images/st/converters-list.webp)

| Type | Does |
|---|---|
| **Uplink** | Decodes a message that came in |
| **Downlink** | Encodes a message that a rule chain sends out |

Choose the **Script language**: **Rhai** or **JavaScript**. Both scripts are kept; the chosen one runs.

## Uplink: the decoder

`decoder(payload, metadata)` gets:

- `payload`: the message as bytes. Turn it into what you need with `decodeToString(payload)` or `decodeToJson(payload)`.
- `metadata`: text values about the message. It always has `integrationName`. An MQTT integration adds `topic`. A LoRaWAN integration adds values such as `deviceName`, `devEui`, `fPort`, `rssi` and `snr`. Your own pairs from the integration's **Metadata** setting are added too.

It returns one object, or a list of objects for several devices:

| Field | Required | Meaning |
|---|---|---|
| `deviceName` and `deviceType` | yes, or the asset pair | Name and device profile of the device |
| `assetName` and `assetType` | instead of the device pair | Name and profile of an asset |
| `telemetry` | no | Values to save as time series. An object, or `{ts, values}` with a time in milliseconds, or a list of those |
| `attributes` | no | Values to save as server attributes |
| `deviceLabel` / `assetLabel` | no | Label, used when the device is created |
| `customerName` | no | Customer to assign to, used when the device is created. Created if missing |
| `groupName` | no | Entity group to add to, used when the device is created. Created if missing |

### Example

A flow meter sends this JSON to an HTTP integration:

```json
{"serial": "FM-1001", "fw": "2.4.1", "flow": 12.7, "total": 48213}
```

The decoder in Rhai:

```js
let data = decodeToJson(payload);
#{
  deviceName: "Flow meter " + data.serial,
  deviceType: "Flow meter",
  attributes: #{ firmware: data.fw },
  telemetry: #{ flow: data.flow, total: data.total }
}
```

The result: a device **Flow meter FM-1001** with profile **Flow meter**, the attribute `firmware`, and the time series `flow` and `total`. The integration answers the sender with:

```json
{"status": "ok", "deviceName": "Flow meter FM-1001", "messagesRouted": 2}
```

The same in JavaScript:

```js
var data = decodeToJson(payload);
return {
  deviceName: 'Flow meter ' + data.serial,
  deviceType: 'Flow meter',
  attributes: { firmware: data.fw },
  telemetry: { flow: data.flow, total: data.total }
};
```

### Test it

Click **Test decoder function** next to the script. Paste a **Payload**, choose its content type, add **Metadata** if the script reads it, and click **Test**. The output appears beside it. **Apply** takes the script back into the converter.

### Advanced decoding parameters

**Update only keys list**: values of these keys are saved only when they differ from the previous message of the same device. Use it for values that rarely change, such as a firmware version, so that they are not stored again with every message.

## Downlink: the encoder

`encoder(msg, metadata, msgType)` gets the rule engine message, its metadata and its type. It returns:

| Field | Meaning |
|---|---|
| `contentType` | `JSON`, `TEXT` or `BINARY` (Base64) |
| `data` | The payload as text |
| `metadata` | Values for the integration. For MQTT, `topic` is the topic to publish to |

In Rhai:

```js
#{
  contentType: "JSON",
  data: to_json(#{ setpoint: msg.setpoint }),
  metadata: #{ topic: "plant/" + metadata.deviceName + "/set" }
}
```

A rule chain sends through it with the [integration downlink](/docs/user-guide/rule-engine-2-0/nodes/action/integration-downlink/) node.

## Move a converter

**Export converter** saves a converter as a file; **Import converter** loads one. A converter belongs to its tenant and cannot be used by an integration of another tenant.

Related: [Integrations](/docs/user-guide/integrations/), [Script language (Rhai)](/docs/user-guide/rhai/)
