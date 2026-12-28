+++
title = "Customer details"
description = "Adds message originator customer details."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **customer details** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Adds message originator customer details.

Adds message originator customer details into message or message metadata. Useful in multi-customer solutions where we need dynamically use customer contact information such as email, phone, address, etc.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Select details** | empty |  |
| **Add the values to** | `DATA` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "detailsList": [],
  "fetchTo": "DATA"
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
