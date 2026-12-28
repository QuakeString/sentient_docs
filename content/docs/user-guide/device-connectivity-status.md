+++
title = "Device connection state"
description = "How SENTIENT IIoT knows whether a device is active, and how to act when it falls silent."
aliases = ["/docs/user-guide/rule-engine-2-0/tutorials/device-online-offline/", "/docs/user-guide/psm/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
SENTIENT IIoT keeps track of every device: is it connected, when did it last send something. You see it as **Active** or **Inactive** in the device list, and can use it in dashboards, alarms and rules.

## What is recorded

For each device, as server attributes:

| Attribute | Meaning |
|---|---|
| `active` | `true` while the device is counted as active |
| `lastActivityTime` | When it last sent telemetry or attributes |
| `lastConnectTime`, `lastDisconnectTime` | When its connection was last opened and closed |
| `inactivityAlarmTime` | When it was last found inactive |

## When a device is inactive

A device is inactive when it has sent nothing for the **inactivity timeout**. The default is 10 minutes.

- For one device: set the server attribute `inactivityTimeout`, in milliseconds. A logger that sends once an hour needs for example `7200000`. The change takes effect at once.
- For the whole server: the system administrator sets the environment variable `DEFAULT_INACTIVITY_TIMEOUT`, in seconds.

## Act on it

Each change makes an event in the rule chain of the device. In the **message type switch** they leave on these links:

| Link | When |
|---|---|
| **Connect Event**, **Disconnect Event** | The connection was opened or closed |
| **Activity Event** | The device sent something after having been inactive |
| **Inactivity Event** | The device was silent for the inactivity timeout |

For an alarm when a device stops sending, link **Inactivity Event** to **create alarm** and **Activity Event** to **clear alarm**. See [Raise and clear an alarm](/docs/user-guide/rule-engine-2-0/tutorials/create-clear-alarms/).

## On a dashboard

Show `active` like any other attribute, for example in an entities table with a coloured cell, or use a filter on it to list only the silent devices.

## Good to know

- Devices behind a gateway are tracked one by one. The gateway reports when one of them connects or disconnects.
- A device that sends over HTTP has no lasting connection. For it, only activity counts.
