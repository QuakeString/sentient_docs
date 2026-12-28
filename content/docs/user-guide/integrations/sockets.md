+++
title = "UDP, TCP and CoAP integrations"
description = "Listen on a port for devices that send raw UDP datagrams, TCP streams or CoAP requests."
aliases = ["/docs/user-guide/integrations/coap/", "/docs/user-guide/integrations/tcp/", "/docs/user-guide/integrations/udp/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
Some devices only send bytes to an address and a port: trackers, older data loggers, radio modems. For them SENTIENT IIoT opens a port of its own per integration and decodes what arrives.

| Type | One message is | Settings |
|---|---|---|
| **UDP** | One datagram | **Bind address**, **Port**, **Payload content type** |
| **TCP** | The bytes up to the delimiter. The connection stays open | **Bind address**, **Port**, **Message delimiter** (a line break if not set), **Payload content type** |
| **CoAP** | One request | **Bind address**, **Port** (5683 if not set) |

- **Bind address** `0.0.0.0` listens on all network interfaces of the server.
- Choose a **Port** that nothing else uses. The platform's own device ports are 1883, 8883, 5683 and 5684. With Docker, also publish the port in the compose file.
- **Payload content type** is text if not set. Choose binary when the decoder reads bytes.

## Example

A logger sends one line per measurement over TCP: `LOG7;23.4;1013`.

```js
let parts = decodeToString(payload).split(";");
#{
  deviceName: parts[0],
  deviceType: "Logger",
  telemetry: #{ temperature: parse_float(parts[1]), pressure: parse_int(parts[2]) }
}
```

These ports have no sign-in. Open them only to the network the devices are in.

Related: [Data converters](/docs/user-guide/integrations/decode/), [Integrations](/docs/user-guide/integrations/)
