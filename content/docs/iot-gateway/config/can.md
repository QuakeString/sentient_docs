+++
title = "CAN connector"
description = "Read and write a CAN bus with SENTIENT Gateway on Linux: frame ids, byte positions and scaling."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
The **CAN** connector reads frames from a CAN bus and sends frames to it, for vehicles, mobile machines, engines and battery systems. Each value is described by the id of its frame and the position of its bytes.

## What you need

- A gateway on **Linux** with a CAN adapter that Linux shows as a network interface (SocketCAN), for example `can0`. On other systems the connector reports that it cannot run.
- In Docker, run the gateway with the host network so that it sees the interface.
- The frame ids and the layout of the data, from the device's manual or its DBC file.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **CAN** as type and give it a name, then click **Add**.
3. This connector has no form yet. Its settings are edited as JSON in the configuration editor. Start from the example below, change it and click **Save**.

## Example

```json
{
  "interface": "socketcan",
  "channel": "can0",
  "backend": { "fd": false },
  "reconnectPeriod": 5,
  "devices": [
    {
      "name": "Engine 1",
      "sendDataOnlyOnChange": false,
      "timeseries": [
        {
          "key": "rpm",
          "nodeId": 1918,
          "isExtendedId": true,
          "value": "4:2:big:int",
          "expression": "value / 4"
        }
      ],
      "attributes": [
        {
          "key": "doorOpen",
          "nodeId": 41,
          "value": "4:1:int",
          "expression": "bool(value & 0b00000100)"
        }
      ],
      "serverSideRpc": [
        {
          "method": "setLightLevel",
          "nodeId": 5,
          "dataLength": 2,
          "dataByteorder": "little"
        }
      ]
    }
  ]
}
```

## Settings

| Setting | Meaning |
|---|---|
| `channel` | The CAN interface of Linux, such as `can0` |
| `backend.fd` | `true` for CAN FD |
| `reconnectPeriod` | Seconds before a new try when the bus is down |
| `nodeId`, `isExtendedId` | Id of the frame, and whether it is a 29-bit id |
| `value` | Where the value is in the frame: `start:length:byteorder:type`. `4:2:big:int` is two bytes from byte 4, big-endian, as an integer |
| `expression` | Scaling of the raw `value`: arithmetic, bit operations and comparisons |
| `command` | Only take frames that carry this number at this place, for buses where one id carries several messages |
| `polling` | Ask for the value by sending a frame: `type` `once` or `always`, `period` in seconds and the frame as `dataInHex` |
| `serverSideRpc` | Frames a dashboard may send: fixed `dataInHex`, or the value of the call with `dataLength`, `dataByteorder`, `dataBefore`, `dataAfter` and `dataExpression` |

## When something is wrong

| What you see | What to do |
|---|---|
| The connector does not start | The interface does not exist or is down. Check with `ip link show can0` |
| No frames | Wrong bit rate of the interface, or missing termination of the bus |
| Wrong numbers | Check start byte, length and byte order against the manual |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
