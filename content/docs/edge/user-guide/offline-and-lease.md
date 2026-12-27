+++
title = "Work offline"
description = "What a SENTIENT Edge does while its server is unreachable, for how long, and what happens on reconnect."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ diagram(name="edge-offline") }}

## While the link is down

Everything at the site goes on:

- Devices and gateways stay connected to the edge and their values are stored.
- Dashboards show live values. Operators sign in as before.
- Rule chains, calculated fields and alarm rules run. Alarms are raised and shown.
- Scheduler events for the edge's devices run. Shift reports set to run on the edge are made at the end of the shift.
- Recipes can be sent to the machines.

Only things that need the server wait: email and other outside notifications, and the server's view of the site. Values and changes for the server wait in the outbox. **Edge status** shows the link as disconnected and counts what is pending.

On the server, the edge shows as **Disconnected**, and the tenant administrators get a notification after the edge has been away for a minute.

## When the link is back

The edge connects by itself; it retries from every 3 seconds up to every 3 minutes. Then:

1. The edge sends what waited, changes first and telemetry after, in the order it happened.
2. The server sends what waited for the edge.
3. The two sides compare what the edge should hold, and repair any difference.
4. Reports made offline are uploaded, and the server sends the notifications that waited.

## The lease: 7 days

An edge has no licence of its own. The server gives it a lease, valid for 7 days, at each connect and every hour while connected. So an edge that just lost its link can work for 7 more days.

| Time | What happens |
|---|---|
| 2 days before the lease ends | A banner on the edge, and a notification on the server |
| The lease ends | The edge takes in no more data and refuses devices. The screens stay up, with a banner |
| The edge reaches its server again | It gets a new lease and works again at once |

The edge keeps its own tamper-resistant clock for this, so setting the machine's clock back does not extend a lease.

A new edge needs its server once, at the first start: until the first sync nobody can sign in.

## One machine per edge

The server binds each edge to the machine that connects first with its key. A copy of the disk on another machine is refused, and the server shows **Other hardware refused** on the edge's details. After replacing the hardware, click **Re-bind hardware** on the server. See [Manage edges on the server](/docs/edge/config/management/#re-bind-hardware).
