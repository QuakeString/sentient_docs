+++
title = "How SENTIENT Edge works"
description = "What an edge keeps, what the server keeps, how changes travel and who may change what."
aliases = ["/docs/edge/config/edge-cluster-setup/", "/docs/edge/reference/coap-api/", "/docs/edge/reference/gateway-mqtt-api/", "/docs/edge/reference/http-api/", "/docs/edge/reference/lwm2m-api/", "/docs/edge/reference/mqtt-api/", "/docs/edge/reference/protocols/", "/docs/edge/reference/snmp-api/", "/docs/edge/user-guide/entities-and-relations/", "/docs/edge/user-guide/ota-updates/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ diagram(name="edge-architecture") }}

An edge is the SENTIENT IIoT software started with `SENTIENT_MODE=edge`, with its own PostgreSQL and TimescaleDB database. It opens one encrypted connection to port 7070 of its server and keeps it open. Everything between the two travels over that connection, in both directions.

## Two queues, nothing lost

- **Server to edge.** Every change that concerns an edge is put in that edge's queue on the server, also while the edge is offline. The server keeps queued events for 180 days.
- **Edge to server.** Every value and change the edge has to send waits in the edge's outbox until the server confirms it. The page [Cloud events](/docs/edge/features/cloud-events/) shows the outbox.

Each side confirms what it received. What is not confirmed is sent again. After a reconnect the edge also compares what it holds with the server's list, so a lost delete or unassign is repaired.

## What goes where

| Item | Direction | Notes |
|---|---|---|
| Devices with credentials, assets, entity views | Both | The ones assigned to the edge, or created on it |
| Dashboards, with the images and SCADA symbols they use | Both | Screens work offline |
| Rule chains of type Edge | Both | Run on the edge |
| Calculated fields and alarm rules | Server to edge | Calculated on the edge; the server does not calculate them again for that data |
| Telemetry and client attributes | Edge to server | Through the **push to cloud** rule node, with the original time |
| Shared and server attributes | Server to edge | Automatic for the edge's devices |
| Alarms and alarm comments | Both | Same alarm on both sides; acknowledge and clear on either side |
| Commands (RPC) to a device behind an edge | Server to edge, answer back | Also persistent commands |
| Tenant, customers, users, roles, entity groups and their permissions | Server to edge | Read-only on the edge |
| Device and asset profiles, widgets, tenant resources | Server to edge | Shared by all edges; fork to change |
| Recipes | Server to edge | **Send** runs on the edge; the send history goes to the server |
| Scheduler events for one device or asset on this edge | Server to edge | Run on the edge, also offline |
| Report schedules set to run on the edge, with their templates | Server to edge | Reports are made on the edge and sent up |
| Integrations marked as edge template | Server to edge | Run on the edge |
| Notifications | Edge to server | The edge shows them in the app; the server sends email and other channels |
| OTA packages | Server to edge | |
| Version control, AI models, OAuth, domains, mobile settings | Server only | |

## Who may change what

An edge is not a read-only copy. What you may change there depends on how many edges hold the item.

| The item is | On the edge | Example |
|---|---|---|
| Held only by this edge, or created on it | You can change it. The change goes to the server | The dashboard of this pumping station |
| Assigned to two or more edges, or shared by the whole tenant | Read-only. **Fork for this edge** gives the edge its own copy | A dashboard used at ten sites, a device profile |
| Managed by the server | Read-only | Users, roles, customers |

Deleting on the edge follows the same idea. Deleting something the edge created deletes it on the server too. Deleting something the server assigned only unassigns it; the server keeps it.

If the same item is changed on the edge and on the server while they are apart, the server keeps its version and records a conflict. See [Change things on the edge](/docs/edge/user-guide/editing-on-the-edge/).

## Licence, lease and hardware

An edge has no licence and no system administrator. The licence of the server says how many edges you may add. Each time the edge connects, and every hour after that, the server gives it a lease that is valid for 7 days. While the lease is valid the edge works fully, online or offline. See [Work offline](/docs/edge/user-guide/offline-and-lease/).

The server binds an edge to the machine that first connects with its key. Another machine with the same key is refused until you click **Re-bind hardware** on the server.

## Several server nodes

Edges also work with a server that runs as several nodes. An edge connects to any node; the nodes tell each other which events wait, so a change saved on one node reaches an edge connected to another.
