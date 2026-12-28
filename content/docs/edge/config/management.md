+++
title = "Manage edges on the server"
description = "Edge management on the SENTIENT IIoT server: assign devices, dashboards, rule chains and integrations, sync, downlinks, conflicts and statistics."
aliases = ["/docs/edge/config/edge-public-dashboard/", "/docs/edge/config/provision-asset/", "/docs/edge/config/provision-customer/", "/docs/edge/config/provision-dashboard/", "/docs/edge/config/provision-entity-view/", "/docs/edge/config/provision-user/", "/docs/edge/user-guide/db-overview/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
All edges of a tenant are managed on the server, on **Edge management > Instances**. The page lists each edge with its type, label and whether it is **Connected** or **Disconnected**.

## Add, change, delete

- **Add edge** creates an edge and opens its install instructions. See [Install and connect an edge](/docs/edge/getting-started/).
- Click an edge to open its details: name, type, label, description, **Edge key** and **Edge secret**, each with a copy button.
- **Install & Connect Instructions** shows the two files and the command again at any time.
- **Delete edge** removes the edge. A running edge with that key stops at the end of its lease, or at once if it is connected.

The number of edges is limited by the licence of the server and by **Maximum number of edges** in the tenant profile.

## Give an edge its items

Each row has a button per kind of item:

| Button | Assigns |
|---|---|
| **Manage assets** | Assets |
| **Manage devices** | Devices, with their credentials |
| **Manage entity views** | Entity views |
| **Manage dashboards** | Dashboards, with the images and symbols they use |
| **Manage rule chains** | Rule chains of type Edge |
| **Manage integrations** | Integrations marked as edge template |

Open one, click **Assign**, pick the items and confirm. **Unassign from edge** takes an item away from the edge; it stays on the server.

Attributes, relations, calculated fields and alarm rules of an assigned item travel with it. So do the customer that owns it and the profile it uses.

## Edge-template integrations

An integration with **Edge template** switched on never runs on the server. Assign it to edges with **Manage integrations**; it runs on each of them, and its data reaches the server through the edge. Write `${{name}}` in the integration's settings to use the edge's server attribute of that name, for example a different address per site.

## Sync

**Sync Edge** sends everything the edge should hold again and removes from the edge what it should no longer hold. You rarely need it: the edge does the same check by itself after each reconnect.

## Tabs of an edge

| Tab | Shows |
|---|---|
| **Details** | Key, secret, **Hardware and lease**: the machine the edge is bound to and how long its lease is valid |
| **Downlinks** | Each change sent to the edge: **Deployed**, **Pending** or **Failed**. **Retry** queues a failed one again |
| **Conflicts** | Items changed on both sides. See [Change things on the edge](/docs/edge/user-guide/editing-on-the-edge/) |
| **Statistics** | Messages to and from the edge over 24 hours, 7 days or 30 days, the edge's release and the server's, **Upgrade available** |
| **Attributes**, **Latest telemetry**, **Alarms**, **Events**, **Relations**, **Audit logs** | As for any other entity |

## Re-bind hardware

The server binds an edge to the first machine that connects with its key. When you replace that machine, open the edge's details and click **Re-bind hardware**. The next machine that connects with the key is bound to it.

## Customers

**Assign to customer** gives an edge to a customer. The users of that customer can sign in on the edge and see what their roles allow, exactly as on the server.

## Messages for your rule chains

The server's root rule chain gets a message when an edge connects or disconnects, and when an edge creates or deletes a device, asset, entity view or dashboard or changes attributes. The message metadata holds `edgeId` and `edgeName`. Use the **push to edge** rule node on the server to send a message to the edge of its originator.

## Monitoring

`GET /api/edges/metrics` on the server gives one set of figures per edge in the Prometheus text format. It needs the bearer token you set in `SENTIENT_METRICS_TOKEN`.
