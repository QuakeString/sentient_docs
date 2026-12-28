+++
title = "Unassign from customer"
description = "Unassign message originator entity from customer."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **unassign from customer** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Unassign message originator entity from customer.

If the message originator is not assigned to any customer, rule node will do nothing. If the incoming message originator is a dashboard, will try to search for the customer by title specified in the configuration. If customer doesn't exist, the exception will be thrown. Otherwise will unassign the dashboard from retrieved customer. Other entities can be assigned only to one customer, so specified customer title in the configuration will be ignored if the originator isn't a dashboard. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Unassign from specific customer if originator is dashboard** | off | Only dashboards can be assigned to multiple customers at once. If the message originator is a dashboard, you need to explicitly specify the customer's title to unassign from. |
| **Customer title** | empty | Use `$[messageKey]` to extract value from the message and `${metadataKey}` to extract value from the metadata. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "customerNamePattern": "",
  "unassignFromCustomer": false
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
