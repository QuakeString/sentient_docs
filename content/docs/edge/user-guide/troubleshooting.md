+++
title = "Troubleshooting"
description = "A SENTIENT Edge does not connect, nobody can sign in, or data does not reach the server."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
Start with two places: **Edge status** on the edge, and the edge's log:

```bash
cd ~/sentient-edge
docker compose --env-file edge.env -f docker-compose.edge.yml logs --tail 200 sentient-edge
```

| What you see | Cause | What to do |
|---|---|---|
| Sign-in page says **Waiting for the SENTIENT server**: has not reached its server | The edge cannot connect | Check `CLOUD_RPC_HOST` and port 7070 from the edge machine, then `CLOUD_ROUTING_KEY` and `CLOUD_ROUTING_SECRET` |
| Sign-in page says the edge is receiving its first sync | Normal at the first start | Wait until the users have arrived |
| The server shows **Other hardware refused** | Another machine uses this edge's key | Stop the copy, or click **Re-bind hardware** if you replaced the machine |
| The edge is refused after an update | The edge is newer than the server | Update the server, or set `SENTIENT_VERSION` back to the server's release |
| Banner: the lease ended | The edge was offline for more than 7 days | Restore the connection; the edge works again at once |
| An item cannot be changed on the edge | It is shared or managed by the server | See [Change things on the edge](/docs/edge/user-guide/editing-on-the-edge/) |
| Values are on the edge but not on the server | The rule chain does not reach **push to cloud**, or the link is down | Check the edge's root rule chain and **Cloud events** |
| A change on the server does not reach the edge | The item is not assigned, or the downlink failed | Check the assignment, then the **Downlinks** tab of the edge; **Retry** a failed row |
| A dashboard on the edge shows no data for a device | The device is not assigned to the edge | Assign the device, not only the dashboard |
| Certificate error in the log | The fingerprint does not match the server's certificate | Copy `edge.env` again from **Install & Connect Instructions** |

## Sync everything again

On the server, click **Sync Edge** on the edge. It sends everything the edge should hold and removes what it should not.

## Figures for monitoring

`GET /api/cloud/metrics` on the edge and `GET /api/edges/metrics` on the server answer in the Prometheus text format, with the bearer token from `SENTIENT_METRICS_TOKEN`.
