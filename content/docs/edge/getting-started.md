+++
title = "Install and connect an edge"
description = "Add an edge on the SENTIENT IIoT server, start it at the site with Docker, and give it devices and dashboards."
aliases = ["/docs/edge/config/create-device/", "/docs/edge/config/deploying-edge-alongside-iot-gateway/", "/docs/edge/config/provision-device/", "/docs/edge/getting-started-guides/connectivity/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
You add the edge on the server first. The server then gives you two files and one command for the machine at the site.

## What you need

- A SENTIENT IIoT server, release 4.4.2.0 or newer, with a free edge in its licence.
- A machine at the site with Docker: Linux with Docker Engine 24 or newer and the Compose plugin, or Windows with Docker Desktop (WSL 2 backend).
- The site machine reaches the server on TCP port **7070**. The edge calls the server; nothing has to be opened towards the edge.
- On the site machine these ports are free: 8080 (web), 1883 and 8883 (MQTT), 5683 and 5684 (CoAP, UDP).

## Step 1. Add the edge on the server

1. Sign in to the server as tenant administrator.
2. Open **Edge management > Instances**.
3. Click **Add edge**, then **Add new edge**.
4. Enter a **Name** and click **Add**.

SENTIENT IIoT makes the **Edge key** and the **Edge secret** itself, and copies the tenant's edge root rule chain for this edge. The **Install & Connect Instructions** open.

## Step 2. Start the edge at the site

The instructions have a tab for **Linux (Docker)** and one for **Windows (Docker Desktop)**. They hold the real values of your server and this edge, so copy from there. In short:

1. Create a folder:

   ```bash
   mkdir -p ~/sentient-edge/certs && cd ~/sentient-edge
   ```

2. Save the first box as `docker-compose.edge.yml` in that folder.
3. Save the second box as `edge.env` in the same folder. It holds the address of the server and the secret of this edge, so keep the file private. Click **Show the secret** to see the secret in the box.

   ```bash
   CLOUD_RPC_HOST=<server address>
   CLOUD_RPC_PORT=7070
   CLOUD_RPC_SSL_ENABLED=true
   CLOUD_RPC_SSL_FINGERPRINT=<fingerprint of the server's certificate>
   CLOUD_ROUTING_KEY=<edge key>
   CLOUD_ROUTING_SECRET=<edge secret>
   SENTIENT_VERSION=<the server's release>
   ```

4. Start it:

   ```bash
   docker compose --env-file edge.env -f docker-compose.edge.yml up -d
   ```

The first start installs the database and connects to the server. To follow it:

```bash
docker compose --env-file edge.env -f docker-compose.edge.yml logs -f sentient-edge
```

If the edge runs on the same Docker host as the server, use `host.docker.internal` as the server address.

## Step 3. Sign in on the edge

Open `http://<edge machine>:8080` and sign in with a user of the server's tenant. An edge has no users of its own: they arrive from the server with the first sync. Until then the sign-in page says **Waiting for the SENTIENT server**.

On the server, the edge now shows as **Connected** in **Edge management > Instances**.

## Step 4. Give the edge its devices and dashboards

On the server, in the row of the edge:

1. Click **Manage dashboards**, click **Assign**, and pick the dashboards for the site.
2. Click **Manage devices** and assign the devices in the same way. Do the same for assets and entity views if you use them.

They appear on the edge within seconds, with their attributes, relations, calculated fields and alarm rules. Point the machines or the [SENTIENT Gateway](/docs/iot-gateway/) at the edge's address instead of the server's. The device credentials are the same on both sides.

A device that connects to the edge and does not exist yet, for example one a gateway reports, is created on the edge and then on the server, assigned to this edge.

## What next

- [Manage edges on the server](/docs/edge/config/management/)
- [Work offline](/docs/edge/user-guide/offline-and-lease/)
- [Update an edge](/docs/edge/user-guide/update/)
