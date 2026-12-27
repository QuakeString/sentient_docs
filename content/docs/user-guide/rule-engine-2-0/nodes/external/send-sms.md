+++
title = "Send SMS"
description = "Send SMS message."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **send sms** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Send SMS message.

Sends SMS using configured SMS provider.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Phone Numbers To Template** |  | Comma separated Phone Numbers, use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **SMS message Template** |  | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Use system SMS provider settings** | on |  |
| **SMS provider settings** | empty |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "useSystemSmsSettings": true,
  "smsProviderConfiguration": null
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
