+++
title = "Math function"
description = "Apply math function and save the result into the message and/or database."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **math function** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Apply math function and save the result into the message and/or database.

Supports math operations like: ADD, SUB, MULT, DIV, etc and functions: SIN, COS, TAN, SEC, etc. Use 'CUSTOM' operation to specify complex math expressions. You may use constant, message field, metadata field, attribute, and latest time-series as an arguments values. The result of the function may be also stored to message field, metadata field, attribute or time-series value. Primary use case for this rule node is to take one or more values from the database and modify them based on data from the message. Alternative use case is the replacement of simple JavaScript script nodes with more light-weight and performant implementation. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Operation** | `CUSTOM` |  |
| **Arguments** | see below |  |
| **Mathematical Expression** | `(x - 32) / 1.8` | Specify a mathematical expression to evaluate. Default expression demonstrates how to transform Fahrenheit to Celsius. |
| **Type** | `MESSAGE_BODY` |  |
| **Attribute scope** |  |  |
| **Key** | `temperatureCelsius` | This field support templatization. Use `$[messageKey]` to extract value from the message and `${metadataKey}` to extract value from the metadata. |
| **Number of digits after floating point** | `2` | Use 0 to convert result to integer. |
| **Add to message** | off |  |
| **Add to metadata** | off |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "operation": "CUSTOM",
  "customFunction": "(x - 32) / 1.8",
  "arguments": [
    {
      "name": "x",
      "type": "MESSAGE_BODY",
      "key": "temperature"
    }
  ],
  "result": {
    "type": "MESSAGE_BODY",
    "key": "temperatureCelsius",
    "resultValuePrecision": 2,
    "addToBody": false,
    "addToMetadata": false
  }
}
```

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
