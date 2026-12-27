+++
title = "RPC call request"
description = "Sends RPC call to device."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **rpc call request** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Sends RPC call to device.

Expects messages with "method" and "params". Will forward response from device to next nodes. If the RPC call request is originated by REST API call from user, will forward the response to user immediately. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Timeout in seconds** | `60` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "timeoutInSeconds": 60
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
