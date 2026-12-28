+++
title = "Synchronization start"
description = "This Node is now deprecated. Use 'Checkpoint' instead."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **synchronization start** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). This Node is now deprecated. Use "Checkpoint" instead.

This node should be used together with "synchronization end" node. This node will put messages into queue based on message originator id. Subsequent messages will not be processed until the previous message processing is completed or timeout event occurs. Size of the queue per originator and timeout values are configurable on a system level.

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
