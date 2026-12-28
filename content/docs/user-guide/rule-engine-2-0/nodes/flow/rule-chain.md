+++
title = "Rule chain"
description = "Route to another rule chain."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **rule chain** node is a flow node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Route to another rule chain.

Routes messages to another rule chain for processing.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Forward message to the originator's default rule chain** | off | If enabled, message will be forwarded to the originator's default rule chain, or rule chain from configuration, if originator has no default rule chain defined in the entity profile. |
| **Rule chain** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "ruleChainId": null,
  "forwardMsgToDefaultRuleChain": false
}
```

Related: [Flow nodes](/docs/user-guide/rule-engine-2-0/nodes/flow/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
