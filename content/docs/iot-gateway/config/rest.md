+++
title = "REST connector"
description = "Let devices and other systems send data to SENTIENT Gateway with HTTP requests, and let the gateway call them back."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
With the **REST** connector the gateway opens its own HTTP server. Devices and other programs send their data to it with a request. The gateway turns each request into a device with telemetry and attributes. In the other direction it can call an HTTP address when an attribute changes or a dashboard sends a command.

For a system that must be asked for its data, use the [Request connector](/docs/iot-gateway/config/request/).

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **REST** as type and give it a name, then click **Add**.

## Server

| Setting | Meaning |
|---|---|
| **Host**, **Port** | Address and port the gateway listens on. `0.0.0.0` is every interface |
| **Security** | Switch on for HTTPS, with the paths of **Certificate** and **Key** on the gateway machine |

In Docker, publish the port in the compose file.

## Data mapping

Click **Add mapping**. Each mapping is one address of the server.

| Setting | Meaning |
|---|---|
| **Endpoint** | Path on the server, for example `/sensors` |
| **HTTP methods** | The methods allowed, for example POST |
| Security | **Anonymous** or a user name and password that the sender must give |
| **Payload type** | **JSON**. **Custom** converter classes are not loaded by this gateway |
| **Name**, **Profile name** | Device name and device profile: a **Constant**, or taken **From request** with `${...}` |
| **Time series**, **Attributes** | The values to take from the request |
| **Response** | What the sender gets back, **On success** and **On error** |

A device sends:

```bash
curl -X POST http://192.168.1.20:5000/sensors \
  -H "Content-Type: application/json" \
  -d '{"sensorName": "Cold room 2", "sensorType": "Thermometer", "temp": 3.8, "hum": 71}'
```

| Field | Value | Result |
|---|---|---|
| **Name**, from request | `${sensorName}` | `Cold room 2` |
| **Profile name**, from request | `${sensorType}` | `Thermometer` |
| Key `temperature` | `${temp}` | `3.8` |
| Key `humidity` | `${hum}` | `71` |

## Requests mapping

These work in the other direction: SENTIENT IIoT to the device.

| Request type | Use |
|---|---|
| **Attribute request** | A device asks the server for the value of an attribute |
| **Attribute update** | When a shared attribute changes, the gateway calls an address. **Device name filter** and **Attribute filter** choose which |
| **RPC command** | A command from a dashboard calls an address. **Method filter** chooses which |

For the last two: **Request URL expression** and **Value expression** build the address and the body, and may use `${deviceName}`, `${deviceType}`, `${attributeName}` and `${attributeValue}`. **HTTP method**, **HTTP headers**, **Timeout**, **Tries**, **SSL verify** and **Allow redirects** are under the same dialog.

## When something is wrong

| What you see | What to do |
|---|---|
| The sender cannot connect | The port is not published or a firewall blocks it. The host must not be `127.0.0.1` if others send from outside |
| 401 | User name or password of the mapping |
| 404 or 405 | The path or the method does not match a mapping |
| The request is accepted, no device | The name expression finds nothing in the body |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
