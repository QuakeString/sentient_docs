+++
title = "Cloud events"
description = "The Cloud events page of a SENTIENT Edge lists what the edge sends to its server."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
**Edge > Cloud events** exists only on an edge. It lists what the edge sends to its server.

| Filter | Choices |
|---|---|
| **Stream** | **Entities, alarms and relations**, or **Telemetry and attributes** |
| Status | **All**, **Pending**, **Deployed**, **Refused** |

Use it to answer "did this reach the server?":

- **Pending** waits for the server. While the link is down everything new is pending. The edge retries without limit.
- **Deployed** was confirmed by the server.
- **Refused** was refused by the server for good; the row shows the **Refusal reason**. A typical reason is a limit of the server's licence or tenant profile.

Click a row to see the event itself.
