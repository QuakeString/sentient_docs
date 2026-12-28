+++
title = "XMPP connector"
description = "Receive values from devices that report over XMPP chat messages with SENTIENT Gateway."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
A few device families report their values as XMPP messages. With the **XMPP** connector the gateway signs in to an XMPP account, and the messages its devices send become telemetry and attributes.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **XMPP** as type and give it a name, then click **Add**.
3. This connector has no form yet. Its settings are edited as JSON in the configuration editor. Start from the example below, change it and click **Save**.

## Example

```json
{
  "server": {
    "jid": "gateway@xmpp.example.local",
    "password": "<password>",
    "host": "xmpp.example.local",
    "port": 5222,
    "use_ssl": false,
    "disable_starttls": false,
    "force_starttls": true,
    "timeout": 10000,
    "plugins": [ "xep_0030", "xep_0323", "xep_0325" ]
  },
  "devices": [
    {
      "jid": "sensor7@xmpp.example.local/TMP_1101",
      "deviceNameExpression": "${serialNumber}",
      "deviceTypeExpression": "Sensor",
      "attributes": [],
      "timeseries": [
        { "key": "temperature", "value": "${temp}" },
        { "key": "humidity", "value": "${hum}" }
      ],
      "attributeUpdates": [
        { "attributeOnPlatform": "interval", "valueExpression": "{\"${attributeKey}\":\"${attributeValue}\"}" }
      ],
      "serverSideRpc": [
        { "methodRPC": "restart", "withResponse": true, "valueExpression": "${params}" }
      ]
    }
  ]
}
```

## Settings

| Setting | Meaning |
|---|---|
| `server.jid`, `password` | The account of the gateway |
| `host`, `port` | Address of the XMPP server |
| `use_ssl`, `force_starttls`, `disable_starttls` | How the connection is encrypted. The certificate of the server is checked; for a private authority name it in `caCert` |
| `devices[].jid` | The account of the device |
| `deviceNameExpression`, `deviceTypeExpression` | Device name and device profile, fixed or from the message |
| `attributes`, `timeseries` | Key and a path into the message |
| `attributeUpdates`, `serverSideRpc` | Send a changed shared attribute or a dashboard command to the device as a message |

A dropped connection is set up again by itself.

## When something is wrong

| What you see | What to do |
|---|---|
| Sign-in fails | Account, password, and the encryption the server asks for |
| Certificate error | Name the authority of the server's certificate in `caCert` |
| Signed in, no values | The device's `jid` does not match, or the paths do not fit its messages |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
