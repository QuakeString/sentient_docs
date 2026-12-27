+++
title = "Calculated fields"
description = "Pushes incoming messages to calculated fields service."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **calculated fields** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Pushes incoming messages to calculated fields service.

Node enables the processing of calculated fields without persisting incoming messages to the database. By default, the processing of calculated fields is triggered by the save attributes and save time series nodes. This rule node accepts the same messages as these nodes but allows you to trigger the processing of calculated fields independently, ensuring that derived data can be computed and utilized in real time without storing the original message in the database.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
