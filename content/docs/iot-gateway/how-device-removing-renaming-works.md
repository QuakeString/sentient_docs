+++
title = "Renamed and removed devices"
description = "What happens when you rename or delete a device that a gateway reports."

[extra]
status = "checked"
checked = "gateway 4.21.0"
+++
A connector creates its devices in SENTIENT IIoT under the name from its configuration. Later you may want another name, or you may delete a device.

## Rename a device

Rename it in SENTIENT IIoT, on the device's page. The gateway is told and remembers the new name. From then on:

- the values keep coming to the same device, under its new name;
- its history, alarms and dashboards stay as they are;
- methods called on the device still reach the right machine.

The name in the connector configuration does not have to be changed. The gateway keeps the link between the two names, also across a restart.

## Delete a device

When you delete a device in SENTIENT IIoT, the gateway is told and forgets it. If the connector still reads the machine, the device is created again with the next values, empty. So to remove a machine for good, first take it out of the connector, then delete the device.

## A device that is silent

A machine that is switched off is not deleted. With **Checking device activity** in the [general configuration](/docs/iot-gateway/configuration/), a device that sends nothing for the set time is shown as disconnected, and as connected again with its next value.
