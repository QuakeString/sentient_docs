+++
title = "Questions and answers"
description = "Short answers to what people ask first about the SENTIENT IIoT Platform."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
## The platform

**What do I need to run it?**
One computer for the server, with Docker, Windows or Linux. A small plant runs on an ordinary industrial PC. See [Install](/docs/installation/).

**Does it need the internet?**
No. Server, gateways, screens and this documentation work inside a closed network. The internet is needed only for what lives there: the licence check, updates, email and chat services, hosted AI models.

**Which database does it use?**
PostgreSQL. For a lot of time series data, choose PostgreSQL with TimescaleDB or with ClickHouse at installation.

**In which languages is the interface?**
In 63 languages. A user who never chose one gets the language of the browser or phone.

**Can several companies use one server?**
Yes. Each tenant is separate from the others, and inside a tenant each customer sees only what is assigned to it. See [Roles](/docs/administration/roles/).

## Machines and data

**Which machines can I connect?**
PLCs from Siemens, Allen-Bradley, Beckhoff, Mitsubishi and Omron, anything with Modbus, OPC UA, BACnet, MQTT, SNMP and more, through [SENTIENT Gateway](/docs/iot-gateway/#connectors). Devices you program yourself connect directly: see [How to connect your device](/docs/reference/protocols/).

**What happens when the network to the server fails?**
The gateway keeps the values and sends them when the link is back, with their original time.

**How fast is the data?**
A gateway reads as fast as you set it, down to fractions of a second for most protocols. Screens update live as values arrive; they do not poll.

**How long is data kept?**
As long as you want. A limit can be set per tenant. See [Time series data](/docs/user-guide/telemetry/).

**Can I write to a machine?**
Yes, with switches, buttons and inputs on a screen, with recipes, and from rules. Who may do so is set with roles. See [Commands to devices](/docs/user-guide/rpc/).

## Working with it

**Do I have to program?**
No. Connecting machines, screens, alarm rules and calculated fields are set up in forms. Scripts are there for what forms cannot express; they are written in Rhai, a small and safe language. See [Script language](/docs/user-guide/rhai/).

**Can other systems get the data?**
Yes: over the [REST API](/docs/reference/rest-api/), with rule chains that send to other systems, and with [integrations](/docs/user-guide/integrations/) in the other direction.

**Is there a mobile app?**
Yes, for Android. See [Mobile app](/docs/mobile/).

**How do I back up?**
With SENTIENT Platform Manager, or with the steps under [Backup and restore](/docs/operations/backup-restore/).

**How do I update?**
See [Upgrade](/docs/operations/upgrade/). The server tells you when a new release is out.

## Help

**Something does not work. Where do I look?**
Start at [Troubleshooting](/docs/troubleshooting/). It lists the error codes of the server and what to do about each.

**How do I reach support?**
Write to [support@invenia.in](mailto:support@invenia.in) with the version, what you did and what you saw.
