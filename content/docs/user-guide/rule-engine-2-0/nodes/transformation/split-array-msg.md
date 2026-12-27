+++
title = "Split array msg"
description = "Split array message into several messages."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **split array msg** node is a transformation node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Split array message into several messages.

Splits an array message into individual elements, with each element sent as a separate message. All outbound messages will have the same type and metadata as the original array message. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

Related: [Transformation nodes](/docs/user-guide/rule-engine-2-0/nodes/transformation/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
