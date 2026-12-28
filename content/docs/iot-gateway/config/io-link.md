+++
title = "IO-Link master connector"
description = "Read smart sensors on an IO-Link master with SENTIENT Gateway, without a PLC: find the sensors, pick their values, read and change their settings."
weight = 245

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
{{ video(n="2.6") }}

IO-Link is a standard for smart sensors that many makers use. The sensors are plugged into a box with several ports, the **IO-Link master**. SENTIENT Gateway reads the master over the network, with no PLC in between, and SENTIENT IIoT gets one device for each sensor.

## Prepare the master

On the master's own web page:

1. Switch on the **REST interface**. The connector uses the standard IO-Link REST interface.
2. Add the description file (**IODD**) of each sensor type. With it, the values come with their names and units.

## Add the connector

1. Open the connectors of your gateway and add a new one.
2. As type choose **IO-Link Master**, and give it a name.
3. Enter the **IP address** of the master.
4. Click **Test connection**. The answer names the master and says how many ports it has and how many have a sensor.

| Setting | Means |
|---|---|
| **Sign-in** | **None**, or **User name and password** when the master asks for a sign-in on its REST interface |
| **Use HTTPS** | For a master that serves its REST interface over HTTPS |
| **Wait for an answer (ms)** | How long the gateway waits for the master |

## Set up the sensors

1. Open the tab **Sensors** and click **Find sensors**. You see each port, the sensor on it and its **Live value**, so you can check that you have the right one.
2. Click **Set up** on a port.
3. Give the device a clear name.
4. Under **Values**, all values of the sensor are ticked. Remove what you do not need. Each value is sent under its key.
5. Click **Add**, do the same for the other sensors, and **Save** the connector.

The state of a port says what is there: *Sensor connected*, *Digital input*, *Digital output*, *Port is off*, *Nothing plugged in*. For a port that is off, **Turn on** makes the master talk to the sensor; this changes the port's setting in the master and stays after a restart.

**How often to read** sets the period for the values and for the settings.

### A sensor without a description file

Without the IODD of a sensor, its values have no names. Add the file on the master's web page, or use **Add value** to pick a value from the raw data: the **First bit** (counted from the right end, as the bit offset in the sensor's manual), the **Number of bits**, the **Kind of value** and a multiplier, for example 0.1 when the sensor counts tenths.

## Settings of a sensor

A sensor also has settings stored in it, for example a switching distance or a limit. In the dialog of the sensor, click **Add setting** and pick one by its name, or type its number (index) from the sensor's manual.

Settings are read now and then and saved as attributes of the device. With **Can be changed** on, changing the shared attribute with this key in SENTIENT IIoT writes the new value into the sensor.

## Vibration sensors for asset health

For a vibration sensor, **Use for asset health** sends its vibration to the [SENTIENT Asset Monitoring and Reporting system](/docs/asset-health/). Choose which value is **Vibration X**, **Y**, **Z** and the **Temperature**, and how often the raw waveform is recorded. A recording takes about 40 seconds, and the live values stand still for that time. Once the connector is saved, **Place on a machine** puts the sensor on its machine.

## When a sensor breaks

Plug a new sensor of the same type into the same port. The device goes on by itself. If another type is plugged in, the port shows *Not read: this port was set up for …* until you set it up again.

## Related

- [Connectors](/docs/iot-gateway/#connectors)
- [Sensors for asset health](/docs/asset-health/sensors/)
