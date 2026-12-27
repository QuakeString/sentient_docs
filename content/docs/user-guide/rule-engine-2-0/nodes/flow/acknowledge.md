+++
title = "Acknowledge"
description = "Acknowledge message processing."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **acknowledge** node is a flow node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Acknowledge message processing.

Acknowledges that the message has been processed successfully.

## Outputs

The node sends the message on through one of these outputs:

- **Success**

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "ackStrategy": "SUCCESS"
}
```

Related: [Flow nodes](/docs/user-guide/rule-engine-2-0/nodes/flow/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
