+++
title = "RPC call reply"
description = "Sends reply to RPC call from device."
aliases = ["/docs/reference/actions/rpc-plugin-action/", "/docs/reference/plugins/rpc/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **rpc call reply** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Sends reply to RPC call from device.

Expects messages with any message type. Will forward message body to the device. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Service Id** | `serviceId` |  |
| **Session Id** | `sessionId` |  |
| **Request Id** | `requestId` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "serviceIdMetaDataAttribute": "serviceId",
  "sessionIdMetaDataAttribute": "sessionId",
  "requestIdMetaDataAttribute": "requestId"
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
