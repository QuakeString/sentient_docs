+++
title = "Calculate delta"
description = "Calculate delta between telemetry values."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **calculate delta** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Calculate delta between telemetry values.

Calculates the delta (difference) between current and previous telemetry values for specified keys.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Input value key** |  |  |
| **Output value key** |  |  |
| **Number of digits after floating point** |  |  |
| **Tell Failure if delta is negative** |  | Rule node forces failure of message processing if delta value is negative. |
| **Use caching** |  | Rule node will cache the value of "{{inputValueKey}}" that arrives from the incoming message to improve performance. Note that the cache will not be updated if you modify the "{{inputValueKey}}" value elsewhere. |
| **Input value key** |  | If enabled, the rule node will add the "{{periodValueKey}}" to the outbound message. |
| **Period value key** |  |  |
| **Exclude zero deltas from outbound message** |  | If enabled, the "{{outputValueKey}}" output key will be added to the outbound message if its value is not zero. |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "keys": [],
  "useAbsoluteValue": false,
  "addDeltaKeys": true,
  "deltaSuffix": "_delta",
  "roundToDecimals": null
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
