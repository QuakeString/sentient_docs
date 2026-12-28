+++
title = "Data between edge and server"
description = "How telemetry, attributes, alarms and commands travel between SENTIENT Edge and its server."
aliases = ["/docs/edge/config/subscribe-to-attribute/", "/docs/edge/use-cases/data-filtering-traffic-reduce/", "/docs/edge/use-cases/manage-alarms-rpc-requests/", "/docs/edge/user-guide/alarms/", "/docs/edge/user-guide/edge-attributes/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
## From the edge to the server

Telemetry and client attributes go to the server through a rule node, so you decide what is sent. The edge root rule chain that every new edge gets does this:

| Message | What the edge root rule chain does |
|---|---|
| Post telemetry | **save time series**, then **push to cloud** |
| Post attributes | **save attributes**, then **push to cloud** |
| Attributes updated, attributes deleted | **push to cloud** |
| RPC request from device | **log**, and **push to cloud** |
| RPC request to device | **rpc call request** |

A value is first saved on the edge and then put in the outbox. It keeps its original time, so a value measured during an outage arrives on the server with the time it was measured.

To send less, put a filter or a script node in front of **push to cloud**: for example only values that changed, or one average per minute. To send nothing for a device, do not connect it to **push to cloud**; the values then stay on the edge.

On the server, values from an edge pass the server's rule chain like values from a directly connected device. The server does not run calculated fields and alarm rules again for an item the edge already calculated.

## Automatic, without a rule node

| What | Direction |
|---|---|
| Alarms: created, updated, acknowledged, cleared, comments | Both |
| Shared and server attributes changed on the server for a device of the edge | Server to edge, and on to the device |
| Commands (RPC) sent on the server to a device behind the edge | Server to edge, answer back |
| Device activity: connected, last activity | Edge to server |
| Items created or changed on the edge | Edge to server |
| Recipe send history and generated reports | Edge to server |

An alarm is the same alarm on both sides. An operator at the site can acknowledge it on the edge, or the office can clear it on the server; the other side follows.

## From the server to the edge by rule

The **push to edge** rule node on the server sends a message to the edge that holds the message's originator. Use it when a server rule chain calculates something that the site needs, for example a setpoint saved as an attribute.

## How much is kept on the edge

| Setting in `edge.env` | Default | Meaning |
|---|---|---|
| `EDGE_TELEMETRY_TTL_DAYS` | 90 | Days of telemetry kept on the edge. 0 keeps it for ever |

The outbox is cleaned as the server confirms. A change that has waited 45 days raises a daily notification to the tenant administrators on the edge.
