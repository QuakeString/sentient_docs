+++
title = "SENTIENT Edge"
description = "A SENTIENT IIoT instance at the site that keeps working without its server and catches up when the link returns."
aliases = ["/docs/edge/api/", "/docs/edge/faq/", "/docs/edge/getting-started-guides/", "/docs/edge/getting-started-guides/what-is-edge/", "/docs/edge/use-cases/", "/docs/edge/use-cases/overview/", "/docs/edge/user-guide/install/config/", "/docs/edge/user-guide/install/how-to-change-config/", "/docs/user-guide/edge-computing/"]

[extra]
status = "checked"
checked = "4.4.3.30"
hide_children = true
+++
{{ video(n="8.8") }}

SENTIENT Edge is SENTIENT IIoT running at a site: a pumping station, a production hall, a remote plant. It works together with your SENTIENT IIoT server. The machines send their values to the edge, the edge stores and processes them on the spot, and sends them on to the server. When the connection to the server is gone, the edge keeps working, and it sends everything that waited once the connection is back.

{{ diagram(name="edge-overview") }}

## When to use it

- **The site must work without the internet.** Dashboards, alarms, rule chains, calculated fields, scheduler events and shift reports run on the edge itself.
- **Operators at the site need fast screens.** They open the edge's own address and get live values straight from the machines.
- **The head office needs every site in one place.** The server holds the data of all edges, with the original timestamps.
- **The connection is slow or paid by volume.** A rule chain on the edge decides what is sent to the server.

## How the two sides work together

| | On the edge | On the server |
|---|---|---|
| Devices, assets, dashboards, rule chains | The ones you assign to this edge, kept the same on both sides | All of them |
| Telemetry, attributes, alarms | Stored and shown locally | Received from the edge and stored |
| Users, roles, customers, profiles | Arrive from the server, read-only | Managed here |
| Sign-in | With the same users as on the server | |
| Licence | None of its own: the server allows the edge to run | The licence sets how many edges you may add |

It is the same software as the server, started in edge mode. So an edge looks and works like the server, with two extra pages (**Edge status** and **Cloud events**) and without the things only a server does.

## Start here

1. [Install and connect an edge](/docs/edge/getting-started/): add the edge on the server, start it at the site, give it devices and dashboards.
2. [How SENTIENT Edge works](/docs/edge/edge-architecture/): what is kept where, and who may change what.
3. [Work offline](/docs/edge/user-guide/offline-and-lease/): what happens when the link is down, and for how long.

## All pages

| Page | What it covers |
|---|---|
| [Manage edges on the server](/docs/edge/config/management/) | Assign devices, assets, dashboards, rule chains and integrations; sync; downlinks, conflicts, statistics |
| [Data between edge and server](/docs/edge/user-guide/telemetry-sync/) | Telemetry, attributes, alarms and commands, in both directions |
| [Change things on the edge](/docs/edge/user-guide/editing-on-the-edge/) | What is read-only, forking a shared item, conflicts |
| [Rule chains for edges](/docs/edge/rule-engine/rule-chain-templates/) | Rule chain templates and the edge root rule chain |
| [Reports, scheduler and notifications](/docs/edge/user-guide/reports-and-scheduler/) | What runs on the edge and what the server does |
| [Edge status](/docs/edge/features/edge-status/) and [Cloud events](/docs/edge/features/cloud-events/) | The two pages only an edge has |
| [Encrypted link](/docs/edge/user-guide/grpc-over-ssl/) | Encryption between edge and server, certificates |
| [Update an edge](/docs/edge/user-guide/update/) | Order of updates, the command |
| [Settings](/docs/edge/reference/settings/) | Environment variables of the edge and of the server's edge port |
| [Troubleshooting](/docs/edge/user-guide/troubleshooting/) | The edge does not connect, nobody can sign in, data does not arrive |
