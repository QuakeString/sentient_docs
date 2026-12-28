+++
title = "BLE connector"
description = "Read Bluetooth Low Energy sensors with SENTIENT Gateway: characteristics, notifications and writes."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
The **BLE** connector reads Bluetooth Low Energy devices near the gateway, such as temperature and humidity sensors, beacons and hand tools. It reads characteristics, listens for notifications, and writes characteristics.

## What you need

- A gateway with a Bluetooth adapter. BLE is part of the Docker image.
- In Docker, the container uses the Bluetooth service of the host. Add this to the gateway service in the compose file:

```yaml
    volumes:
      - /run/dbus/system_bus_socket:/run/dbus/system_bus_socket
```

- The MAC address of the device and the UUIDs of its characteristics, from its manual or a BLE scanner app.

## Add the connector

1. In SENTIENT IIoT, open the gateway and click **Connectors configuration**.
2. Add a connector, choose **BLE** as type and give it a name, then click **Add**.
3. This connector has no form yet. Its settings are edited as JSON in the configuration editor. Start from the example below, change it and click **Save**.

## Example

```json
{
  "passiveScanMode": true,
  "scanner": { "timeout": 10000 },
  "devices": [
    {
      "name": "Cold room sensor",
      "MACAddress": "4C:65:A8:DF:85:C0",
      "pollPeriod": 60000,
      "timeout": 10000,
      "connectRetry": 5,
      "waitAfterConnectRetries": 10,
      "telemetry": [
        {
          "key": "temperature",
          "method": "notify",
          "characteristicUUID": "226CAA55-6476-4566-7562-66734470666D",
          "valueExpression": "[2]"
        }
      ],
      "attributes": [
        {
          "key": "name",
          "method": "read",
          "characteristicUUID": "00002A00-0000-1000-8000-00805F9B34FB",
          "valueExpression": "[:]"
        }
      ],
      "serverSideRpc": [
        {
          "methodRPC": "setInterval",
          "withResponse": true,
          "characteristicUUID": "00002A00-0000-1000-8000-00805F9B34FB",
          "methodProcessing": "write"
        }
      ]
    }
  ]
}
```

## Settings

| Setting | Meaning |
|---|---|
| `name`, `MACAddress` | Device name in SENTIENT IIoT and the address of the BLE device |
| `pollPeriod`, `timeout` | How often values are read and how long to wait, in milliseconds |
| `connectRetry`, `waitAfterConnectRetries` | How often to try again, and the pause after that in seconds |
| `telemetry`, `attributes` | The values. `method` is `read` or `notify` |
| `characteristicUUID` | The characteristic to read |
| `valueExpression` | Which bytes to take: `[2]` is the third byte, `[0:2]` the first two, `[:]` all. Text around it is kept |
| `serverSideRpc` | Methods for dashboards. `methodProcessing` is `read`, `write` or `notify` |

## When something is wrong

| What you see | What to do |
|---|---|
| The connector does not start in Docker | The host's Bluetooth service socket is not mounted, or the host has no adapter |
| The device is not found | It is out of range, asleep, or connected to a phone. Most BLE devices accept one connection |
| No values with `notify` | The characteristic does not send notifications. Use `read` |

## Related

- [All connectors](/docs/iot-gateway/#connectors)
- [Write values to devices](/docs/iot-gateway/rpc-write/)
