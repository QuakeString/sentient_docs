+++
title = "MQTT device API"
description = "Topics and messages for a device that connects to SENTIENT IIoT over MQTT: telemetry, attributes, commands, claiming."
aliases = ["/docs/reference/mqtt-sparkplug-api/", "/docs/reference/mqtt-v5-errors-code/", "/docs/reference/python-client-sdk/", "/docs/reference/micropython-client-sdk/", "/docs/reference/circuitpython-client-sdk/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A device connects to SENTIENT IIoT as an MQTT client, publishes its values and subscribes to what the server sends. Any MQTT library works.

## Connect

| | |
|---|---|
| Address | The address of SENTIENT IIoT |
| Port | **1883**, or **8883** with TLS |
| User name | The **access token** of the device. No password |
| Client ID | Any |

A device with the credentials type **MQTT Basic** uses the client ID, user name and password set there. A device with an **X.509 certificate** connects on 8883 with its certificate. See [Device credentials](/docs/user-guide/device-credentials/).

Instead of `me`, a topic may carry the id of the device: `v1/devices/<device id>/telemetry`. It is the same thing.

## Send telemetry

Publish to `v1/devices/me/telemetry`:

```json
{"temperature": 21.5, "running": true, "mode": "auto"}
```

The server stamps the time. To send your own time, in milliseconds:

```json
{"ts": 1798404352273, "values": {"temperature": 20.1}}
```

Several readings in one message are a list of those.

## Send attributes

Publish to `v1/devices/me/attributes`. They become client attributes:

```json
{"firmware": "1.4.2", "serial": "A-100"}
```

## Read attributes

1. Subscribe to `v1/devices/me/attributes/response/+`.
2. Publish to `v1/devices/me/attributes/request/1`, where `1` is a number you choose:

```json
{"clientKeys": "firmware", "sharedKeys": "interval,target"}
```

3. The answer comes on `v1/devices/me/attributes/response/1`:

```json
{"client": {"firmware": "1.4.2"}, "shared": {"interval": 30, "target": 55.5}}
```

## Get told when a shared attribute changes

Subscribe to `v1/devices/me/attributes`. When somebody changes a shared attribute of the device, it gets:

```json
{"interval": 45}
```

This is the way to send settings to a device. Read them once after connecting, as above, since a change made while the device was offline is not sent again.

## Answer commands (RPC)

Subscribe to `v1/devices/me/rpc/request/+`. A command from a dashboard or a rule arrives on `v1/devices/me/rpc/request/<request id>`:

```json
{"method": "setSpeed", "params": {"rpm": 1200}}
```

Publish the answer to `v1/devices/me/rpc/response/<request id>`, with the same request id:

```json
{"ok": true, "speed": 1200}
```

The request id is a text, not a number. Take it from the topic as it is. A command that expects no answer (one-way) needs none.

## Call the server (RPC from the device)

Publish to `v1/devices/me/rpc/request/<number>`:

```json
{"method": "getTime", "params": {}}
```

The message goes to the rule chain as an RPC request from the device. An answer comes on `v1/devices/me/rpc/response/<number>` only if the rule chain sends one.

## Claim a device

A device says that it may be claimed by whoever knows a secret, for a limited time. Publish to `v1/devices/me/claim`:

```json
{"secretKey": "A1B2C3", "durationMs": 60000}
```

See [Claiming devices](/docs/user-guide/claiming-devices/).

## Register itself (provisioning)

A device without credentials connects with the user name `provision` and asks for them on `/provision/request`; the answer comes on `/provision/response`. See [Device provisioning](/docs/user-guide/device-provisioning/).

## Your own topics and formats

In the [device profile](/docs/user-guide/device-profiles/), under transport configuration, MQTT devices can use other topic names for telemetry and attributes, with `+` and `#`, and Protobuf in place of JSON.

## Example in Python

```python
import json, time
import paho.mqtt.client as mqtt

TOKEN = "<access token>"

def on_message(client, userdata, msg):
    print(msg.topic, msg.payload.decode())
    if msg.topic.startswith("v1/devices/me/rpc/request/"):
        answer_topic = msg.topic.replace("request", "response")
        client.publish(answer_topic, json.dumps({"ok": True}), qos=1)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(TOKEN)
client.on_message = on_message
client.connect("<address of SENTIENT IIoT>", 1883, 60)
client.subscribe("v1/devices/me/attributes", qos=1)
client.subscribe("v1/devices/me/rpc/request/+", qos=1)
client.loop_start()

while True:
    client.publish("v1/devices/me/telemetry", json.dumps({"temperature": 21.5}), qos=1)
    time.sleep(10)
```

## When something is wrong

| What you see | What to do |
|---|---|
| The connection is refused | Wrong access token, or the wrong port |
| Connected, no values | Wrong topic, or the message is not valid JSON |
| The connection drops again and again | Two devices use the same credentials and the same client ID |
| No commands arrive | The device did not subscribe to `v1/devices/me/rpc/request/+` |

## Related

- [How to connect your device](/docs/reference/protocols/)
- [Gateway MQTT API](/docs/reference/gateway-mqtt-api/)
