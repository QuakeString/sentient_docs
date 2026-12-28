+++
title = "Change things on the edge"
description = "What you can change on a SENTIENT Edge, forking a shared item for one edge, and resolving conflicts."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
## What is read-only

On the edge, an item you cannot change shows why:

| Message | Meaning | What to do |
|---|---|---|
| Managed by the SENTIENT IIoT server | Users, roles, customers, groups, recipes, report templates and schedules | Change it on the server |
| Also assigned to other edges | A dashboard, rule chain, device or asset that two or more edges hold | Change it on the server for all edges, or fork it |
| Shared by every edge of the tenant | Device and asset profiles | Change it on the server, or fork it |

Everything that only this edge holds can be changed on the edge: its own dashboards, rule chains, devices, assets, entity views and their calculated fields and alarm rules. The change goes to the server.

## Fork for this edge

**Fork for this edge** gives the edge its own copy of a shared dashboard, rule chain or profile. The copy is named after the original and the edge. The server assigns the copy to this edge only and takes the original away from it; other edges keep the original.

- **Rule chain.** Shared rule chains that call the forked one are forked too. The edge's own rule chains and profiles that used the original now use the copy.
- **Dashboard.** The edge's own dashboards and profiles that link to the original now link to the copy.
- **Profile.** The copy gets the original's calculated fields and alarm rules, and this edge's devices or assets of that profile move to it.

After the fork a message tells you what moved. If something shared still points at the original, a dialog lists it, so you can fork that too or change it on the server.

## Conflicts

A conflict happens when the same item was changed on the edge and on the server before the edge's change arrived, usually during an outage.

1. The server keeps its own version and sends it to the edge again.
2. The edge's version is not thrown away. It is stored with the conflict.
3. On the server, open the edge and its **Conflicts** tab. Each row shows the item and **Open: the server's version is in use**.
4. Click **View the edge's version**, then choose **Apply the edge's version** or **Keep the server's version**.

Nothing is overwritten without someone deciding.

## Limits for what an edge creates

An edge may create devices, assets, dashboards and rule chains itself, up to an allowance the server gives it with each lease: what is left under the server's licence and the tenant profile. **Edge status** shows it under **What this edge can hold**. Items the server assigns are never refused.
