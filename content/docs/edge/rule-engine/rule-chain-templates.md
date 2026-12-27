+++
title = "Rule chains for edges"
description = "Edge rule chains and rule chain templates: what an edge runs and how a new edge gets its root rule chain."
aliases = ["/docs/edge/rule-engine/provision-rule-chains/", "/docs/edge/rule-engine/queues/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
An edge runs rule chains of type **Edge**. They are made on the server, on **Edge management > Rule chain templates**, with the same editor as other rule chains, and reach an edge when you assign them.

## The edge root rule chain

Each tenant has one template marked as edge root. When you add an edge, SENTIENT IIoT copies that template into a new rule chain named after the edge, and makes it the root rule chain of that edge. So every edge has its own root rule chain from the start:

- changing it on the edge or on the server changes this edge only,
- changing the template changes what the next new edge gets, not the edges you already have.

The template saves telemetry and attributes and sends them to the server with **push to cloud**. See [Data between edge and server](/docs/edge/user-guide/telemetry-sync/).

## More rule chains

1. On the server, open **Edge management > Rule chain templates** and add a rule chain.
2. Open **Edge management > Instances**, click **Manage rule chains** on the edge and assign it.

If an assigned rule chain passes messages to another rule chain that is not assigned, the server tells you which ones are missing. Assign those too.

## Nodes that matter on an edge

| Node | Where | Does |
|---|---|---|
| [push to cloud](/docs/user-guide/rule-engine-2-0/nodes/external/push-to-cloud/) | On the edge | Puts the message in the outbox for the server |
| [push to edge](/docs/user-guide/rule-engine-2-0/nodes/action/push-to-edge/) | On the server | Sends the message to the edge that holds its originator |

Nodes that need the internet or the server's secrets, such as the AI request node, are for the server. Email and other outside notifications from an edge are sent by the server.
