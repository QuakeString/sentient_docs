+++
title = "Edge status"
description = "The Edge status page of a SENTIENT Edge: server link, uplink, downlink, lease, resources and recent problems."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
**Edge > Edge status** exists only on an edge. It is a dashboard that shows how the edge and its server stand.

| Card | Shows |
|---|---|
| **Server link** | **Connected**, **Syncing**, **Disconnected** or **Not connecting**, and for how long; the server's address and version; last connect, last disconnect and last sync; whether the link is **Encrypted** and how the server's certificate is trusted |
| **Uplink** | Changes going to the server: what is pending (entities, alarms and relations; telemetry and attributes), the oldest pending change, what was delivered, retried and refused by the server |
| **Downlink** | Changes from the server: applied, failed to apply, and how many devices, assets, dashboards and rule chains were received |
| **Lease and licence** | **Valid until** of the lease from the server with the days or hours left, and the server's licence tier. With no valid lease it says why |
| **This edge** | Name, type, routing key, edge version, uptime, host |
| **Edge resources** | CPU, memory, disk and database of the edge machine |
| **What this edge can hold** | Devices, assets, dashboards and rule chains: how many it holds and how many it may hold. The limit applies to what is created on the edge; what the server assigns always arrives |
| **Recent problems** | What the server refused or what failed, with time and message |

Two charts cover the last 24 hours: **Uplink**, with the pending count and what was delivered per minute, and **Server link**, which also shows short outages.

Counts on the cards are since the edge last started.

The top bar of every page on an edge shows the state of the server link with the number of pending changes, so an operator always sees that this is the edge and whether it is connected.

**Open Cloud events** leads to the [outbox](/docs/edge/features/cloud-events/).

## Not encrypted

If the card says **Not encrypted**, the edge sends its key and data in clear. Set `CLOUD_RPC_SSL_ENABLED=true` and `CLOUD_RPC_SSL_FINGERPRINT` from the server's install instructions. See [Encrypted link](/docs/edge/user-guide/grpc-over-ssl/).
