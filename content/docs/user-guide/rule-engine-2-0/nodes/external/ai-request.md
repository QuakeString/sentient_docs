+++
title = "AI request"
description = "Sends a request to an AI model using system and user prompts. Supports JSON mode."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **AI request** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Sends a request to an AI model using system and user prompts. Supports JSON mode.

Prompts may use message patterns: $[key] for data and ${key} for metadata. The answer replaces the message data: the JSON object the model returned, or {"response": " "} otherwise.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Model** |  |  |
| **System prompt** | see below |  |
| **User prompt** |  |  |
| **Text** | `JSON` |  |
| **JSON Schema** |  | While any valid JSON Schema can be entered, this rule node only supports a limited subset of its features. See node documentation for details. |
| **Must be from 1 second to 10 minutes.** | `60` |  |
| **Force acknowledgement** | on | If enabled, the incoming message is acknowledged immediately. The model's response is then enqueued as a separate, new message. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "systemPrompt": "You are a helpful AI assistant. Your primary function is to process the user's request and respond with a valid JSON object. Do not include any text, explanations, or markdown formatting before or after the JSON output.",
  "responseFormat": {
    "type": "JSON"
  },
  "timeoutSeconds": 60,
  "forceAck": true
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
