+++
title = "What is SENTIENT IIoT?"
description = "What the SENTIENT IIoT Platform does for a plant, what belongs to it, and how the parts work together."
aliases = ["/docs/user-guide/overview/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="1.1") }}

The **SENTIENT IIoT Platform** brings the data of your machines to one place and makes it useful: live screens, alarms, reports and analysis, for the people who run and maintain the plant.

## What you do with it

| You want to | SENTIENT IIoT gives you |
|---|---|
| See what the plant is doing | [Dashboards](/docs/user-guide/dashboards/) and SCADA screens with live values, on a PC, a wall screen or a phone |
| Be told when something is wrong | [Alarm rules](/docs/user-guide/alarm-rules/) with delay and severity, and [notifications](/docs/user-guide/notifications/) by email, SMS and chat |
| Know what happened | History of every value, [reports](/docs/reports/) as PDF and spreadsheet, the [audit log](/docs/user-guide/audit-log/) |
| Compute figures | [Calculated fields](/docs/user-guide/calculated-fields/): energy per day, running hours, totals per line |
| Act by itself | The [rule engine](/docs/user-guide/rule-engine-2-0/overview/): react to values and events, tell other systems |
| Operate machines | [Commands](/docs/user-guide/rpc/) and set points from a screen, [recipes](/docs/user-guide/recipes/) |
| Look after machines | The [SENTIENT Asset Monitoring and Reporting system](/docs/asset-health/): condition, vibration analysis, work orders |
| Get help from AI | The [AI assistant](/docs/ai/) and the MCP server for your own agents |

## What belongs to it

{{ diagram(name="architecture") }}

| Part | Does |
|---|---|
| **SENTIENT IIoT Platform** | The server: takes in the data, stores it, runs rules and alarms, and serves the web interface |
| **SENTIENT Gateway** | Runs near the machines and reads PLCs, meters, drives and sensors over their own protocols. See [SENTIENT Gateway](/docs/iot-gateway/) |
| **SENTIENT Edge** | A small SENTIENT IIoT for a remote site that keeps working without the link to the server. See [SENTIENT Edge](/docs/edge/) |
| **SENTIENT Platform Manager** | Installs, updates and backs up the server from a Windows PC. See [Install](/docs/installation/) |
| **Mobile app** | Dashboards and alarms on a phone. See [Mobile app](/docs/mobile/) |

The server is one program with its database beside it. A plant runs it on one machine, in Docker or on Windows or Linux, with no cluster to look after.

## Who uses it

- **Operators** watch screens and handle alarms.
- **Maintenance** follows the condition of machines and plans work.
- **Engineers** connect machines, build screens and rules.
- **Managers** read reports and compare lines, shifts and sites.
- **Machine builders and integrators** give each of their customers an own, separate view of the same server.

## Next

- [First login](/docs/getting-started-guides/first-login/)
- [Quick setup](/docs/getting-started-guides/helloworld/)
- [All videos](/docs/videos/)
