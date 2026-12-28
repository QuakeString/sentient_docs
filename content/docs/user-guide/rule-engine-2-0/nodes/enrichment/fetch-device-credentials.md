+++
title = "Fetch device credentials"
description = "Adds device credentials to the message or message metadata."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **fetch device credentials** node is an enrichment node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Adds device credentials to the message or message metadata.

If message originator type is Device and device credentials was successfully fetched, rule node enriches message or message metadata with credentialsType and credentials properties. Useful when you need to fetch device credentials and use them for further message processing. For example, use device credentials to interact with external systems.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

| Setting | Default | Notes |
|---|---|---|
| **Fetch credentials to** | `METADATA` |  |

Open the node in the rule chain editor to change these. The **Description** and **Debug** settings are the same for every node.

## Stored configuration

This is how a new node of this kind is stored in an exported rule chain file:

```json
{
  "fetchTo": "METADATA"
}
```

Related: [Enrichment nodes](/docs/user-guide/rule-engine-2-0/nodes/enrichment/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
