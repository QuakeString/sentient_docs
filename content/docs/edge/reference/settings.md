+++
title = "Settings"
description = "Environment variables of SENTIENT Edge and of the edge port on the SENTIENT IIoT server."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
## On the edge

Set these in `edge.env`, next to `docker-compose.edge.yml`.

| Variable | Default | Meaning |
|---|---|---|
| `CLOUD_RPC_HOST` | required | Address of the server |
| `CLOUD_RPC_PORT` | `7070` | Edge port of the server |
| `CLOUD_RPC_SSL_ENABLED` | `true` | Encrypt the link |
| `CLOUD_RPC_SSL_FINGERPRINT` | not set | SHA-256 fingerprint of the server's certificate |
| `CLOUD_RPC_SSL_CERT` | not set | A certificate authority file to trust instead, under `/etc/sentient/certs` |
| `CLOUD_ROUTING_KEY` | required | The **Edge key** |
| `CLOUD_ROUTING_SECRET` | required | The **Edge secret** |
| `CLOUD_REBIND_EDGE` | `false` | Bind this installation to another edge than the one it first connected as, when you gave it the key of a different edge. Set it for one start only |
| `SENTIENT_VERSION` | `latest` | Release of the edge. Keep it on the server's release |
| `EDGE_TELEMETRY_TTL_DAYS` | `90` | Days of telemetry kept on the edge. 0 keeps it for ever |
| `SENTIENT_PG_PASSWORD` | `sentient` | Password of the edge's database. Set your own |
| `SENTIENT_METRICS_TOKEN` | not set | Bearer token for `GET /api/cloud/metrics` |

The compose file sets `SENTIENT_MODE=edge`. Only that value starts an edge; any other value than empty stops the start with an error.

Ports the edge opens on its machine: 8080 (web and REST), 1883 and 8883 (MQTT), 5683 and 5684 (CoAP, UDP). It does not open 7070.

## On the server

| Variable | Default | Meaning |
|---|---|---|
| `EDGES_ENABLED` | `true` | Listen for edges. Set `false` where no edge is used |
| `EDGES_RPC_PORT` | `7070` | The edge port |
| `EDGES_RPC_SSL_ENABLED` | `true` | Encrypt the edge port |
| `EDGES_RPC_SSL_CERT`, `EDGES_RPC_SSL_PRIVATE_KEY` | not set | Your own certificate and key |
| `EDGES_RPC_SSL_HOSTNAMES` | not set | More names for the server's own certificate |
| `EDGES_RPC_PLAINTEXT_ALLOWED` | `true` | Also accept unencrypted edges set up before 4.4.3.0 |
| `EDGES_MAX_SESSIONS` | `1000` | Edges connected at the same time |
| `EDGES_MAX_DOWNLINK_ATTEMPTS` | `10` | Tries before a downlink is marked **Failed** |
| `EDGES_EVENTS_TTL_DAYS` | `180` | Days a queued event waits for an offline edge |
| `EDGES_DISCONNECT_NOTIFICATION_DELAY_MS` | `60000` | How long an edge must be away before the notification |
| `SENTIENT_METRICS_TOKEN` | not set | Bearer token for `GET /api/edges/metrics` |

The bundled server compose files publish port 7070.
