+++
title = "LoRaWAN network servers"
description = "Connect ChirpStack, The Things Stack, The Things Industries, LORIOT, ThingPark or Sigfox: the integration unwraps the network server's message and your decoder reads the device frame."
aliases = ["/docs/user-guide/integrations/chirpstack/", "/docs/user-guide/integrations/loriot/", "/docs/user-guide/integrations/sigfox-example/", "/docs/user-guide/integrations/sigfox/", "/docs/user-guide/integrations/thingpark/", "/docs/user-guide/integrations/tti/", "/docs/user-guide/integrations/ttn/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A LoRaWAN network server does not pass on the bare device frame. It wraps it in a JSON message with radio data. SENTIENT IIoT unwraps that message for the common formats, so your decoder gets the device's own bytes as `payload` and the rest as metadata.

## What the decoder gets

| Metadata | Meaning |
|---|---|
| `deviceName` | Name of the device on the network server |
| `devEui` | Its DevEUI |
| `fPort` | The LoRaWAN port of the frame |
| `rssi`, `snr` | Signal strength and signal-to-noise ratio |

If SENTIENT IIoT does not recognise the format, nothing is lost: the decoder gets the whole JSON message as `payload` and can read it with `decodeToJson(payload)`.

A decoder for a sensor that sends temperature as two bytes, in tenths of a degree:

```js
let name = metadata.deviceName ?? metadata.devEui;
let raw = (payload[0] * 256) + payload[1];
#{
  deviceName: name,
  deviceType: "LoRaWAN sensor",
  attributes: #{ devEui: metadata.devEui },
  telemetry: #{ temperature: raw / 10.0, rssi: parse_int(metadata.rssi) }
}
```

Metadata values are text, so turn a number into one with `parse_int` or `parse_float` before you save it.

## The types

| Type | How it connects | Main settings |
|---|---|---|
| **ChirpStack** | MQTT: SENTIENT IIoT subscribes at the broker of ChirpStack. Or as a webhook | Host, port, topic filters, credentials; or the endpoint URL |
| **The Things Stack**, **The Things Industries** | MQTT to the cluster | **Region host**, for example `eu1.cloud.thethings.network`, **Application ID**, **API key** |
| **LORIOT** | Webhook: LORIOT posts to the endpoint URL | **Base URL**, endpoint URL, headers filter. **Register this endpoint as an HTTP push output in Loriot** can create the output for you, with **Server**, **Domain** and the sign-in of your LORIOT account |
| **ThingPark**, **ThingPark Enterprise** | Webhook | Endpoint URL; under **Security**, the **Application Server ID (AS ID)** and **Application Server key (AS Key)** as set in ThingPark, and **Maximum time difference (seconds)** |
| **Sigfox** | Webhook: a callback in the Sigfox backend posts to the endpoint URL | Endpoint URL, headers filter |

For a webhook type, copy the **HTTP endpoint URL** from the **Connection** step and enter it in the network server. It has the same form and the same answers as the [HTTP integration](/docs/user-guide/integrations/http/).

## Set it up

1. In the network server, register your gateways and devices as usual.
2. In SENTIENT IIoT, open **Integration center > Integrations**, click **Add integration** and choose the type.
3. Write the [decoder](/docs/user-guide/integrations/decode/) for your device's frame.
4. Fill in **Connection**. For MQTT types, click **Check connection**. For webhook types, enter the endpoint URL in the network server.
5. Leave **Allow creating devices/assets** on, so each device that sends appears by itself.

Switch on **Debug mode** for the first messages and open **See debug events** to see what arrives.
