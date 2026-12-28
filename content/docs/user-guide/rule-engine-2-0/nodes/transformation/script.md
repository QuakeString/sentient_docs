+++
title = "Script"
description = "Transform message using script."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **script** node is a transformation node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Transform message using script.

Transforms message payload and metadata using JavaScript or Rhai script.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Script language** | `JS` |  |
| **JavaScript function** | `return {msg: msg, metadata: metadata, msgType: msgType};` |  |
| **Rhai function** | `#{msg: msg, metadata: metadata, msgType: msgType}` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "jsScript": "return {msg: msg, metadata: metadata, msgType: msgType};",
  "rhaiScript": "#{msg: msg, metadata: metadata, msgType: msgType}",
  "scriptLang": "JS"
}
```

Related: [Transformation nodes](/docs/user-guide/rule-engine-2-0/nodes/transformation/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
