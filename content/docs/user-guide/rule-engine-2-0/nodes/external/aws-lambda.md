+++
title = "AWS Lambda"
description = "Invoke AWS Lambda function."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **aws lambda** node is an external node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Invoke AWS Lambda function.

Invokes AWS Lambda function with message payload.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Function name** | empty |  |
| **Qualifier** | `$LATEST` | If the qualifier is not specified, the default qualifier "$LATEST" will be used. |
| **AWS Access Key ID** | empty |  |
| **AWS Secret Access Key** | empty |  |
| **AWS Region** | `us-east-1` |  |
| **Connection timeout** | `10` | The amount of time to wait in seconds when initially establishing a connection before giving up and timing out. A value of 0 means infinity, and is not recommended. |
| **Request timeout** | `5` | The amount of time to wait in seconds for the request to complete before giving up and timing out. A value of 0 means infinity, and is not recommended. |
| **Tell Failure if AWS Lambda function execution raises exception** | off | Rule node forces failure of message processing if AWS Lambda function execution raises exception. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "functionName": "",
  "qualifier": "$LATEST",
  "accessKey": "",
  "secretKey": "",
  "region": "us-east-1",
  "connectionTimeout": 10,
  "requestTimeout": 5,
  "tellFailureIfFuncThrowsExc": false
}
```

Related: [External nodes](/docs/user-guide/rule-engine-2-0/nodes/external/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
