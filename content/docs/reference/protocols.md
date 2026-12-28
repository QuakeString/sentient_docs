+++
title = "How to connect your device"
description = "The ways a device can send data to SENTIENT IIoT: MQTT, HTTP, CoAP, LwM2M, or through SENTIENT Gateway."

aliases = ["/docs/getting-started-guides/connectivity/", "/docs/devices-library/sensy32/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A device can talk to SENTIENT IIoT directly, or through a gateway. Which way is right depends on the device.

| The device | Use | Port |
|---|---|---|
| can be programmed and has a network connection (ESP32, Raspberry Pi, a PC program) | [MQTT](/docs/reference/mqtt-api/) | 1883, with TLS 8883 |
| can only send an HTTP request, or sends rarely | [HTTP](/docs/reference/http-api/) | the port of the web interface |
| is very small or runs on a battery | [CoAP](/docs/reference/coap-api/) | UDP 5683 |
| speaks LwM2M | [LwM2M](/docs/reference/lwm2m-api/) | |
| is a PLC, a meter, a drive or another machine with its own protocol | [SENTIENT Gateway](/docs/iot-gateway/) | |
| sends to a network server or a broker in a format of its own | [Integrations](/docs/user-guide/integrations/) | |
| is behind your own gateway program | [Gateway MQTT API](/docs/reference/gateway-mqtt-api/) | 1883 |

## What every way has in common

- A device signs in with its **credentials**, usually an access token. You find it on the device's page under **Manage credentials**.
- A device sends **telemetry** (values over time) and **attributes** (facts about itself), reads **shared attributes** (settings you give it) and answers **RPC** calls (commands).
- Values are JSON: `{"temperature": 21.5, "running": true}`.

MQTT is the best first choice: it is the only one where commands reach the device at once and in both directions.

## Try it now

With the access token of a device and `curl`, one line sends a value:

```bash
curl -X POST http://<address of SENTIENT IIoT>/api/v1/<access token>/telemetry \
  -H "Content-Type: application/json" -d '{"temperature": 21.5}'
```

Open the device and look at **Latest telemetry**.
