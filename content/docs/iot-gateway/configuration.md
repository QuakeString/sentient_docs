+++
title = "General configuration"
description = "The general settings of a gateway: connection, storage, logs, statistics, remote configuration and remote shell."
aliases = ["/docs/iot-gateway/guides/how-to-enable-remote-configuration/", "/docs/iot-gateway/guides/how-to-enable-remote-logging/", "/docs/iot-gateway/guides/how-to-enable-remote-shell/", "/docs/iot-gateway/guides/how-to-use-gateway-shell/"]

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
Besides its connectors, a gateway has general settings. Open the gateway in SENTIENT IIoT and click **General configuration**. Changes are sent to the gateway when you save.

## General

| Setting | Meaning |
|---|---|
| **Platform host**, **Platform port** | Address and MQTT port of SENTIENT IIoT |
| **Security** | How the gateway signs in: **Access Token**, **Username and Password**, or with TLS and certificate files |
| **Remote Configuration** | Lets you configure the gateway from SENTIENT IIoT. Leave it on |
| **Remote shell** | Lets you run commands on the gateway computer from the Remote Shell widget. Off by default. See below |
| **Report strategy** | The default for all keys. See [Report strategies](/docs/iot-gateway/features-overview/report-strategy/) |

If you change host, port or security to something that does not work, the gateway goes back to the last connection that worked.

## Logs

| Setting | Meaning |
|---|---|
| **Date format**, **Log format** | How a line of the log looks |
| **Remote logging** with **Log level** | Sends the messages of the gateway to SENTIENT IIoT, where you read them on the gateway's page |
| **Local logging** | Per part (General, Service, Connection, Storage, Extension): **Log level**, **File path**, **Log saving period** and **Backup count**, the number of old files kept |

Each connector has its own **Logging level** in its settings. Set it to DEBUG while you look for a fault, and back to INFO after.

## Storage

The storage holds values that could not be sent yet.

| Storage type | Meaning |
|---|---|
| **Memory storage** | Fastest. Values still waiting are lost when the gateway stops |
| **File storage**, **SQLITE** | Kept on disk. Values survive a restart and are sent when the server is back |

| Setting | Meaning |
|---|---|
| **Maximum records in storage**, **Maximum number of files** | How much may wait. When the storage is full, new values are dropped until there is room again, and the log says so |
| **Read record count in storage**, **Maximum event pack size** | How many values are sent in one message |
| **Data folder path** | Where the files are |
| Days to keep | How long a value may wait before it is removed, 7 days by default |

In Docker, keep the data volume of the compose file. Without it the waiting values are lost when the container is made new.

## Statistics

The gateway reports about itself as telemetry of the gateway device: messages sent and stored, values pushed, memory and processor use. You see them under statistics on the gateway's page and can put them on a dashboard.

With **Custom send period (in sec)** you set how often. Under commands you add your own entries: a command on the gateway computer whose result becomes a telemetry key.

## Other

| Setting | Meaning |
|---|---|
| **Checking device activity** | With **Inactivity timeout (in sec)** and **Inactivity check period (in sec)**: a device that sends nothing for this time is shown as disconnected |
| **Min pack send delay (in ms)** | Pause between two messages to the server. Smaller is faster and uses more processor |
| QoS | 0 at most once, 1 at least once. With 1 a stored value is removed only when the server confirmed it |

## Remote shell

With **Remote shell** on, the **Remote Shell** widget on the gateway's page is a command line on the gateway computer. Commands run with the rights of the gateway's own user; on Windows this is the system account.

Everybody who may open this gateway in SENTIENT IIoT can then run commands on that computer. Switch it on for a repair, and off again.

## Related

- [Local web page](/docs/iot-gateway/admin-ui/)
- [Service methods of the gateway](/docs/iot-gateway/guides/how-to-use-gateway-rpc-methods/)
