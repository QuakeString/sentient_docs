+++
title = "Check fields presence"
description = "Check message data using script."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **check fields presence** node is a filter node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Check message data using script.

Evaluates message data using JavaScript or Rhai script and returns boolean result.

## Outputs

The node sends the message on through one of these outputs:

- **True**
- **False**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Message field names** |  |  |
| **Metadata field names** |  |  |
| **Check that all specified fields are present** |  | If selected, checks that all specified keys are present in the message data and metadata. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "jsScript": "return msg.temperature > 20;",
  "rhaiScript": "msg.temperature > 20",
  "scriptLang": "JS"
}
```

Related: [Filter nodes](/docs/user-guide/rule-engine-2-0/nodes/filter/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
