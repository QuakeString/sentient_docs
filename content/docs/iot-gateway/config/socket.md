+++
title = "Socket connector"
description = "Receive raw TCP or UDP data from devices with SENTIENT Gateway and cut the bytes into values."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
Some devices just open a TCP connection, or send UDP packets, with their values as text or bytes. The **Socket** connector listens for them and cuts each message into values by byte position.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **Socket** as type and give it a name, then click **Add**.

## Socket

| Setting | Meaning |
|---|---|
| **Connection type** | TCP or UDP |
| **Address**, **Port** | Where the gateway listens. `0.0.0.0` is every interface |
| **Buffer size** | Size of one received block in bytes |

In Docker, publish the port in the compose file.

## Devices

Click **Add device**.

| Setting | Meaning |
|---|---|
| **Address filter** | Which sender is this device, as address and port. `*` stands for any: `192.168.1.50:*`, or `*:*` for every sender |
| **Device name**, **Device profile** | Name and device profile in SENTIENT IIoT |
| Encoding | How bytes become text, `utf-8` by default |

## Values

Each key under **Time series** and **Attributes** takes a slice of the message:

| Setting | Meaning |
|---|---|
| **Key** | Name of the value |
| **Byte** from, to | First byte, counted from 0, and the byte after the last one. `-1` as end means to the end of the message |

A device sends `23.4;61`:

| Key | From | To | Result |
|---|---|---|---|
| `temperature` | 0 | 4 | `23.4` |
| `humidity` | 5 | -1 | `61` |

## In the other direction

| List | Use |
|---|---|
| **Attribute requests** | A device asks for an attribute. **Request expression** recognises the question, **Attribute name expression** takes the name from it |
| **Attribute updates** | A changed shared attribute is sent to the device as bytes |
| **RPC methods** | A command from a dashboard is sent to the device. **With Response** waits for its answer |

The gateway can only write to a TCP device while its connection is open.

## When something is wrong

| What you see | What to do |
|---|---|
| Nothing arrives | The port is not published, or the device sends to another address |
| Data arrives, no device | The address filter does not match the sender. Try `*:*` first |
| Values are cut wrong | Check the byte positions against a real message, and the buffer size for long messages |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
