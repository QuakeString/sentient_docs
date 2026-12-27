+++
title = "REST call reply"
description = "Sends reply to REST API call to rule engine."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **rest call reply** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Sends reply to REST API call to rule engine.

Expects messages with any message type. Forwards incoming message as a reply to REST API call sent to rule engine. Output connections: Success , Failure .

## How to use it

> **Not working in 4.4.3.30.** This node has nothing to answer. The server has no REST API that sends a request into a rule chain and waits for the reply, so a message that reaches this node is not returned to any caller. To answer a device, use the [rpc call reply](/docs/user-guide/rule-engine-2-0/nodes/action/rpc-call-reply/) node.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Service Id** | `serviceId` |  |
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
