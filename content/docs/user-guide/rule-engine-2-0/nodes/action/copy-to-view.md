+++
title = "Copy to view"
description = "Copy attributes from asset/device to entity view and changes message originator to related entity view."

[extra]
status = "checked"
checked = "4.4.3.30"
generated = true
+++
The **copy to view** node is an action node of the [rule engine](/docs/user-guide/rule-engine-2-0/overview/). Copy attributes from asset/device to entity view and changes message originator to related entity view.

Copy attributes from asset/device to related entity view according to entity view configuration. Copy will be done only for attributes that are between start and end dates and according to attribute keys configuration. Changes message originator to related entity view and produces new messages according to count of updated entity views. Output connections: Success , Failure .

## Outputs

The node sends the message on through one of these outputs:

- **Success**
- **Failure**

## Settings

This node has no settings of its own. It has only the name, the **Description** and **Debug** that every node has.

Related: [Action nodes](/docs/user-guide/rule-engine-2-0/nodes/action/), [All rule nodes](/docs/user-guide/rule-engine-2-0/nodes/), [Script language (Rhai)](/docs/user-guide/rhai/)
