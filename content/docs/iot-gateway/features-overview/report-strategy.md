+++
title = "Report strategies"
description = "Choose when a gateway sends a value: on every read, on change, at a fixed period, or both."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
A connector may read a value every second. Sending it every second is often a waste: most values do not change. The **Report strategy** says when a read value is sent to SENTIENT IIoT.

| Report strategy | A value is sent |
|---|---|
| **On received** | Every time it is read. The default |
| **On value change** | Only when it differs from the last one sent |
| **On report period** | Once per **Report period**, with the latest value |
| **On value change or report period** | When it changes, and at least once per period |

**On value change or report period** suits most process values: you see every change at once, and a value that stands still is confirmed regularly, so that "no data" always means a fault.

## Where to set it

From general to specific. The more specific one wins.

1. **Gateway**: under **General configuration**, for everything.
2. **Connector**: in the settings of the connector, where the connector offers it.
3. **Key**: in the settings of a single key. In a [key sheet](/docs/iot-gateway/key-sheets/) you can set it for many rows at once.

The period is in milliseconds.

## Good to know

- Numbers count as changed when they differ by more than 0.001, or by more than 0.1 % for small readings.
- A dashboard that shows "last update" of a key shows when it was last sent, not when it was last read.
