+++
title = "Generator"
description = "Generate messages for testing."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **generator** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Generate messages for testing.

Generates messages at configured rate for testing purposes.

## Outputs

The node sends the message on through one of these outputs:

- **Success**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Generated messages limit (0 - unlimited)** | `10` |  |
| **Generation frequency in seconds** | `1` |  |
| **Originator** |  |  |
| **Rhai** | see below |  |
| **Rhai** | `JS` |  |
| **Rhai** | see below |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "msgCount": 10,
  "periodInSeconds": 1,
  "originatorId": null,
  "originatorType": "DEVICE",
  "scriptLang": "JS",
  "jsScript": "var msg = { temp: 42, humidity: 77 };\nvar metadata = { data: 40 };\nvar msgType = \"POST_TELEMETRY_REQUEST\";\n\nreturn { msg: msg, metadata: metadata, msgType: msgType };",
  "rhaiScript": "let msg = #{temp: 42, humidity: 77};\nlet metadata = #{data: \"40\"};\nlet msgType = \"POST_TELEMETRY_REQUEST\";\n\n#{msg: msg, metadata: metadata, msgType: msgType}"
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
