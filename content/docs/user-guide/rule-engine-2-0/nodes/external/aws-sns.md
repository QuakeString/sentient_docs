+++
title = "AWS SNS"
description = "Publish to AWS SNS."
aliases = ["/docs/reference/plugins/sns/"]

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **aws sns** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Publish to AWS SNS.

Publishes message to AWS SNS topic.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Topic ARN pattern** | `arn:aws:sns:us-east-1:123456789012:MyTopic` | Use `${metadataKey}` for value from metadata, `$[messageKey]` for value from message body. |
| **AWS Access Key ID** | empty |  |
| **AWS Secret Access Key** | empty |  |
| **AWS Region** | `us-east-1` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "topicArnPattern": "arn:aws:sns:us-east-1:123456789012:MyTopic",
  "accessKeyId": null,
  "secretAccessKey": null,
  "region": "us-east-1"
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
