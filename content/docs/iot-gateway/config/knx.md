+++
title = "KNX connector"
description = "Read and write KNX group addresses of a building installation with SENTIENT Gateway over KNXnet/IP."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
The **KNX** connector connects the gateway to a KNX installation through a KNX IP interface or router. It listens to group addresses, such as temperatures, switches and blinds, and writes to them.

KNX Secure is not supported. A secure connection type stops the connector with a clear message.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **KNX** as type and give it a name, then click **Add**.
3. This connector has no form yet. Its settings are edited as JSON in the configuration editor. Start from the example below, change it and click **Save**.

## Example

```json
{
  "client": {
    "type": "AUTOMATIC",
    "addressFormat": "LONG",
    "gatewayIP": "192.168.1.160",
    "gatewayPort": 3671,
    "individualAddress": "1.0.10",
    "autoReconnect": true,
    "autoReconnectWait": 3
  },
  "devices": [
    {
      "deviceInfo": {
        "deviceNameExpressionSource": "constant",
        "deviceNameExpression": "Meeting room 1",
        "deviceProfileExpressionSource": "constant",
        "deviceProfileNameExpression": "Room"
      },
      "pollPeriod": 5000,
      "timeseries": [
        { "type": "temperature", "key": "temperature", "groupAddress": "1/0/6" },
        { "type": "humidity", "key": "humidity", "groupAddress": "1/0/7" }
      ],
      "attributes": []
    }
  ],
  "attributeUpdates": [
    { "deviceNameFilter": ".*", "dataType": "percentU8", "groupAddress": "1/0/9", "key": "brightness" }
  ],
  "serverSideRpc": [
    { "requestType": "write", "deviceNameFilter": ".*", "method": "setBrightness", "dataType": "percentU8", "groupAddress": "1/0/9" }
  ]
}
```

## Settings

| Setting | Meaning |
|---|---|
| `client.type` | `AUTOMATIC` searches for a KNX IP device and uses what it offers. `TUNNELING` and `TUNNELING_TCP` connect to an interface, `ROUTING` joins the multicast group of a router |
| `gatewayIP`, `gatewayPort` | Address of the KNX IP interface. The port is 3671 |
| `individualAddress` | The KNX address the gateway uses |
| `addressFormat` | How group addresses are written: `LONG` is three levels, `1/0/6` |
| `autoReconnect`, `autoReconnectWait` | Connect again after a break, and the pause in seconds |
| `deviceInfo` | Device name and device profile: a `constant`, or an `expression` that reads a group address, such as `Device ${1/0/5}` |
| `pollPeriod` | How often, in milliseconds, the values are asked for |
| `type` or `dataType` | The KNX datapoint type of the group address, for example `temperature`, `humidity`, `switch`, `percentU8`. All datapoint types are supported |
| `attributeUpdates` | A changed shared attribute `key` is written to the group address |
| `serverSideRpc` | Methods for dashboards, `requestType` `read` or `write` |

## When something is wrong

| What you see | What to do |
|---|---|
| No connection | The interface has no free tunnel, or is in another network. In Docker, `ROUTING` and `AUTOMATIC` need the host network |
| Values make no sense | Wrong datapoint type for the group address. Take it from the ETS project |
| A value never comes | The device does not answer read requests on that address (read flag in ETS) |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
