+++
title = "OCPP connector"
description = "Connect electric vehicle charge points to SENTIENT Gateway with OCPP 1.6-J."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
With the **OCPP** connector the gateway is the central system for electric vehicle charge points. The charge points connect to the gateway over a WebSocket (OCPP 1.6-J). Their messages, such as meter values and status, become telemetry and attributes in SENTIENT IIoT.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **OCPP** as type and give it a name, then click **Add**.
3. This connector has no form yet. Its settings are edited as JSON in the configuration editor. Start from the example below, change it and click **Save**.

## Example

```json
{
  "centralSystem": {
    "name": "Central System",
    "host": "0.0.0.0",
    "port": 9000,
    "connection": { "type": "insecure" },
    "security": [
      { "type": "basic", "credentials": [ { "username": "<user>", "password": "<password>" } ] }
    ]
  },
  "chargePoints": [
    {
      "idRegexpPattern": "CP_.*",
      "deviceNameExpression": "${Vendor} ${Model}",
      "deviceTypeExpression": "Charge point",
      "attributes": [
        { "messageTypeFilter": "MeterValues,", "key": "connector", "value": "${connector_id}" }
      ],
      "timeseries": [
        { "messageTypeFilter": "MeterValues,", "key": "energy", "value": "${meter_value[:].sampled_value[:].value}" }
      ],
      "attributeUpdates": [
        { "attributeOnPlatform": "maxCurrent", "valueExpression": "{\"${attributeKey}\":\"${attributeValue}\"}" }
      ],
      "serverSideRpc": [
        { "methodRPC": "reset", "withResponse": true, "valueExpression": "${params}" }
      ]
    }
  ]
}
```

## Settings

| Setting | Meaning |
|---|---|
| `centralSystem.host`, `port` | Where the gateway listens for charge points. In Docker, publish the port |
| `connection.type` | `insecure`, or `tls` with certificate files. If a certificate cannot be read, the connector stops and does not fall back to an open port |
| `security` | What a charge point must present: `token` with a list of tokens, or `basic` with user names and passwords |
| `idRegexpPattern` | Which charge points this entry is for, matched against the id in their address |
| `deviceNameExpression`, `deviceTypeExpression` | Device name and device profile, from the boot message (`${Vendor}`, `${Model}`) or fixed text |
| `messageTypeFilter` | The OCPP messages a key is taken from, such as `MeterValues` or `DataTransfer` |
| `value` | Path into the message |
| `attributeUpdates`, `serverSideRpc` | Send a changed shared attribute or a dashboard command to the charge point |

Set the address of the central system in each charge point to `ws://<gateway address>:9000/<charge point id>`.

## When something is wrong

| What you see | What to do |
|---|---|
| The charge point does not connect | Port not published, wrong address in the charge point, or wrong token or password |
| It connects, no device | Its id does not match `idRegexpPattern` |
| A device, no values | The message type filter or the path does not fit the messages it sends |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
