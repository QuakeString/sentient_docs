+++
title = "Assign to customer"
description = "Assign entity to customer."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **assign to customer** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Assign entity to customer.

Assigns the originator entity to a customer.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Customer title** | empty | Use `$[messageKey]` to extract value from the message and `${metadataKey}` to extract value from the metadata. |
| **Create new customer if it doesn't exist** | off |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "customerNamePattern": "",
  "createCustomerIfNotExists": false
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
