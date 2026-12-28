+++
title = "Update an edge"
description = "Update SENTIENT Edge to a new release: the server first, then the edge."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
**Update the server first, then the edge.** An edge may be older than its server, but the server refuses an edge that is newer.

On the server, the **Statistics** tab of an edge shows the edge's release and the server's, and **Upgrade available** when the edge is behind. **Upgrade Instructions** gives the commands with the right release.

On the edge machine:

1. Open `edge.env` and set `SENTIENT_VERSION` to the server's release, for example:

   ```bash
   SENTIENT_VERSION=4.4.3.30
   ```

2. Start it again with the same command as at the installation:

   ```bash
   cd ~/sentient-edge
   docker compose --env-file edge.env -f docker-compose.edge.yml up -d
   ```

Database changes of the new release are applied at the start. Values that devices send while the edge is stopped are lost unless the device or gateway stores them; the [SENTIENT Gateway](/docs/iot-gateway/) does. What waited in the outbox is sent after the reconnect.

Take a backup of the edge's database volume before an update that changes the database; the release notes say when it does.
