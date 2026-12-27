+++
title = "Sensors for asset health"
description = "Connect vibration sensors to a machine, see that they send, and set how often they measure."
weight = 152

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="7.3") }}

A machine in the SENTIENT Asset Monitoring and Reporting system gets its health from its sensors. After [Set up a machine](/docs/asset-health/machine-setup/), the machine is there but has no data. This page brings the sensors to life.

## Kinds of sensor

| Sensor | Is connected by |
|---|---|
| Wi-Fi sensor | Itself: it sends its data directly to SENTIENT IIoT |
| Sensor with a cable, on a PLC or a measuring unit | SENTIENT Gateway, with the connector of that unit |
| IO-Link sensor | SENTIENT Gateway, with the [IO-Link master connector](/docs/iot-gateway/config/io-link/) and **Use for asset health** |

Each sensor is a device in SENTIENT IIoT.

## Connect a Wi-Fi sensor

1. Open **Devices** and search for the machine. Its sensors are listed, for example one on the motor and one on the pump.
2. Click a sensor and then **Copy access token**. The token is like a key: with it, SENTIENT IIoT knows which sensor is sending.
3. Open the settings page of the sensor itself. Each maker has its own page. Choose your Wi-Fi, type the address of your SENTIENT IIoT server and paste the access token.
4. Save. The sensor starts to send. Do the same for the other sensors.

## See that they send

Open the setup of the machine. Under **Sensors**, each sensor waits for its first data and then goes online; you see it at once, without a reload. A few minutes later the first health score is there.

On the page of the machine, the tab **Sensors** shows for each sensor the Wi-Fi signal, the battery and the last recording. A sensor that goes quiet is shown here too.

## How often a sensor measures

Click the settings button of a sensor. Choose how often it measures: every hour is good for most machines, and more often costs battery. Click **Send to sensor**, and the sensor takes the new settings.

## Mounting

- Mount the sensor on solid metal, close to the bearing, and make it tight. A loose sensor measures itself, not the machine.
- Check the directions: **H** is horizontal, **V** is vertical, **A** is along the shaft. They must match what the setup of the machine says.

## Related

- [Set up a machine](/docs/asset-health/machine-setup/)
- [The page of a machine](/docs/asset-health/machine-page/)
