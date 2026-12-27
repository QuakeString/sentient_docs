+++
title = "Gateway MQTT API"
description = "Topics and messages for your own gateway program that reports many devices over one MQTT connection."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
With this API one program reports many devices over a single MQTT connection. [SENTIENT Gateway](/docs/iot-gateway/) works this way. Use the API when you write a gateway of your own, for example for a radio network or a proprietary bus.

## Connect

Create a device in SENTIENT IIoT and tick **Is gateway**. Connect with its access token as the MQTT user name, as in the [MQTT device API](/docs/reference/mqtt-api/).

The devices behind the gateway need no credentials. They are created when the gateway first names them, and get a relation from the gateway to the device.

## Announce a device

Publish to `v1/gateway/connect`:

```json
{"device": "Meter A", "type": "Meter"}
```

`type` is the device profile. It is used when the device is created. A device named for the first time in a telemetry message is created too, with the default profile.

To report a device as gone, publish `{"device": "Meter A"}` to `v1/gateway/disconnect`.

## Send telemetry

Publish to `v1/gateway/telemetry`. One message can carry several devices and several readings:

```json
{
  "Meter A": [ {"ts": 1798404449423, "values": {"voltage": 231.4}} ],
  "Meter B": [ {"ts": 1798404449423, "values": {"voltage": 229.9}} ]
}
```

## Send attributes

Publish to `v1/gateway/attributes`:

```json
{"Meter A": {"serial": "M-1"}}
```

## Read attributes

Subscribe to `v1/gateway/attributes/response` and publish to `v1/gateway/attributes/request`:

```json
{"id": 1, "device": "Meter A", "client": true, "key": "serial"}
```

The answer:

```json
{"id": 1, "device": "Meter A", "values": {"serial": "M-1"}}
```

`"client": false` asks for a shared attribute.

## Changed shared attributes

Subscribe to `v1/gateway/attributes`. When a shared attribute of one of the devices changes:

```json
{"device": "Meter A", "data": {"limit": 250}}
```

## Commands (RPC)

Subscribe to `v1/gateway/rpc`. A command for one of the devices:

```json
{"device": "Meter A", "data": {"id": 1, "method": "reset", "params": {"x": 1}}}
```

Publish the answer to the same topic, with the same `id`:

```json
{"device": "Meter A", "id": 1, "data": {"done": true}}
```

## Claiming

Publish to `v1/gateway/claim` to make devices claimable:

```json
{"Meter A": {"secretKey": "A1B2C3", "durationMs": 60000}}
```

## Related

- [MQTT device API](/docs/reference/mqtt-api/)
- [SENTIENT Gateway](/docs/iot-gateway/)
