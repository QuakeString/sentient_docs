+++
title = "FANUC FOCAS connector"
description = "Read FANUC CNC machines with SENTIENT Gateway: state, mode, alarms, program, parts count, spindle and feed, parameters, macro variables and PMC values."
weight = 246

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
The **FANUC FOCAS** connector reads FANUC CNC controls over Ethernet. It speaks FOCAS itself: no FANUC library and no CNC option is needed.

## Prepare the CNC

On the embedded Ethernet screen of the CNC, set the IP address and the FOCAS TCP port. The port is **8193** by default.

## Add the connector

1. Open the connectors of your gateway and add a new one with the type **FANUC FOCAS**.
2. Click **+** to add a **Fanuc CNC**: a device name, the profile, the host and the port.
3. Add the keys to read, as time series or attributes. Each has a name for the key on the platform and an **address**.
4. **Save**.

| Setting | Means |
|---|---|
| Poll period | How often the values are read (1000 ms in the default) |
| **Response timeout (ms)** | How long the gateway waits for the CNC |
| **Requests per frame** | How many requests the gateway packs into one frame. 8 suits most CNCs; lower it only if a CNC drops the connection |

## Addresses

Machine values:

| Address | Gives |
|---|---|
| `status.state` | RUNNING, HOLD, STOPPED, IDLE, ALARM or EMERGENCY |
| `status.autText` | The mode: MEM, MDI, JOG and so on |
| `status.runText`, `status.emergencyText` | Run state and emergency state as text |
| `alarm.active`, `alarm.count`, `alarm.first` | Whether an alarm is active, how many, and the first one |
| `program.main`, `program.name`, `program.sequence` | Program number, its name and the sequence number |
| `spindle.actual`, `feed.actual` | Spindle speed and feed rate |
| `position.abs.X`, `position.machine.X`, `position.rel.X`, `position.dist.X` | Positions of an axis |
| `servoLoad.X` | Load of an axis |
| `sysinfo.series`, `axis.names` | Type of the control and the names of its axes |

Numbered tables:

| Address | Gives |
|---|---|
| `param:6711` | A parameter; 6711 is the parts count, 6712 the total |
| `param:1420:1` | A parameter of axis 1 |
| `param:3401.5` | One bit of a parameter |
| `diag:411` | A diagnosis value |
| `macro:500` | A macro variable |
| `pmc:D100`, `pmc:R100.3` | A PMC value, or one bit of it |

Only PMC keys take a value type: `uint8` (the default, one byte), `int16` and `uint16` (two bytes), `int32`, `uint32` and `float32` (four bytes). A PMC bit address (`.0` to `.7`) always reads as a boolean.

## What to do with it

`status.state` over time gives running hours and stops per shift with a [time series aggregation](/docs/user-guide/calculated-fields/time-series-data-aggregation-calculated-field/); `param:6711` gives parts per hour; `alarm.first` feeds an [alarm rule](/docs/user-guide/alarm-rules/).

## Related

- [Connectors](/docs/iot-gateway/#connectors)
- [Key sheets](/docs/iot-gateway/key-sheets/)
