+++
title = "Encrypted link"
description = "The connection between SENTIENT Edge and its server is encrypted by default; how the edge trusts the server's certificate."
aliases = ["/docs/edge/config/edge-behind-proxy/"]

[extra]
status = "checked"
checked = "4.4.3.30"
+++
The edge connects to port 7070 of the server. Since release 4.4.3.0 this connection is encrypted by default, and you do not have to set anything up.

## How the edge trusts the server

| Case | What to set in `edge.env` |
|---|---|
| The server made its own certificate (the default) | `CLOUD_RPC_SSL_FINGERPRINT`, already filled in by the install instructions. The edge trusts exactly this certificate |
| The server uses a certificate from a public authority | Nothing more |
| The server uses a certificate from your own authority | Put the authority's certificate in the `certs` folder and set `CLOUD_RPC_SSL_CERT=/etc/sentient/certs/<file>.pem` |

Without a fingerprint and without a certificate file, the edge trusts a public certificate, or remembers the certificate it sees at its first connection.

## On the server

| Setting | Default | Meaning |
|---|---|---|
| `EDGES_RPC_SSL_ENABLED` | `true` | Encrypt the edge port |
| `EDGES_RPC_SSL_CERT`, `EDGES_RPC_SSL_PRIVATE_KEY` | not set | Your own certificate and key as PEM files. Not set: the server makes its own certificate |
| `EDGES_RPC_SSL_HOSTNAMES` | not set | More names for the server's own certificate, separated by commas |
| `EDGES_RPC_PLAINTEXT_ALLOWED` | `true` | Also accept edges that were set up before encryption, on the same port |

Edges installed before 4.4.3.0 keep connecting without encryption. To move one over, open its **Install & Connect Instructions** on the server, copy the new `edge.env` and start the edge again. When all edges are moved, set `EDGES_RPC_PLAINTEXT_ALLOWED=false` on the server so that it refuses unencrypted edges.

## The secret

The **Edge secret** is the password of the edge. It is in `edge.env` only; keep that file private. If it leaks, delete the edge on the server and add it again, or copy new instructions after changing its credentials.
