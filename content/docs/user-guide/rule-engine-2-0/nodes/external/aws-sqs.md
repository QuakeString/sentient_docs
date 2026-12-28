+++
title = "AWS SQS"
description = "Publish to AWS SQS queue."
aliases = ["/docs/reference/plugins/sqs/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **aws sqs** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Publish to AWS SQS queue.

Sends message to AWS SQS queue.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Queue type** | `STANDARD` |  |
| **Queue URL pattern** | empty | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **Delay (seconds)** | `0` |  |
| **Name** |  |  |
| **AWS Access Key ID** | empty |  |
| **AWS Secret Access Key** | empty |  |
| **AWS Region** | `us-east-1` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "queueType": "STANDARD",
  "queueUrlPattern": "",
  "delaySeconds": 0,
  "accessKeyId": null,
  "secretAccessKey": null,
  "region": "us-east-1",
  "messageAttributes": {}
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
