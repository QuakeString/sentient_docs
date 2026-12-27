+++
title = "Request connector"
description = "Let SENTIENT Gateway ask an HTTP API for data at an interval and store the answers."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
The **Request** connector asks an HTTP address for data at an interval, for example the API of a machine, a weather service or another system, and turns the answers into telemetry and attributes. It can also send a request when an attribute changes or a dashboard sends a command.

For devices that send data by themselves, use the [REST connector](/docs/iot-gateway/config/rest/).

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **Request** as type and give it a name, then click **Add**.
3. This connector has no form yet. Its settings are edited as JSON in the configuration editor. Start from the example below, change it and click **Save**.

## Example

```json
{
  "host": "http://192.168.1.80:5000",
  "SSLVerify": true,
  "security": { "type": "basic", "username": "<user>", "password": "<password>" },
  "mapping": [
    {
      "url": "api/status",
      "httpMethod": "GET",
      "httpHeaders": { "ACCEPT": "application/json" },
      "allowRedirects": true,
      "timeout": 0.5,
      "scanPeriod": 5,
      "converter": {
        "type": "json",
        "deviceNameJsonExpression": "${serial}",
        "deviceTypeJsonExpression": "Dryer",
        "attributes": [
          { "key": "firmware", "type": "string", "value": "${version}" }
        ],
        "telemetry": [
          { "key": "temperature", "type": "double", "value": "${temp}" },
          { "key": "humidity", "type": "double", "value": "${hum}" }
        ]
      }
    }
  ]
}
```

## Settings

| Setting | Meaning |
|---|---|
| `host` | Base address of the API |
| `SSLVerify` | Check the certificate of an HTTPS server |
| `security` | `anonymous`, or `basic` with user name and password |
| `url`, `httpMethod`, `httpHeaders`, `content` | The request: path, method, headers and body |
| `timeout` | Seconds to wait for the answer |
| `scanPeriod` | Seconds between two requests |
| `converter.type` | `json`. Custom converter classes are not loaded by this gateway |
| `deviceNameJsonExpression`, `deviceTypeJsonExpression` | Device name and device profile: fixed text, or `${...}` from the answer |
| `attributes`, `telemetry` | The values, with `key`, `type` and a path into the answer. Several paths can be joined: `${a}:${b}` |
| `attributeUpdates`, `serverSideRpc` | Send a request when a shared attribute changes or a dashboard sends a command |

## When something is wrong

| What you see | What to do |
|---|---|
| Timeouts | The timeout is in seconds and short by default. Raise it for a slow API |
| Certificate error | The server uses a private certificate. Install its authority on the gateway, or switch `SSLVerify` off inside a closed network |
| An answer, no device | The name expression finds nothing in the answer |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
