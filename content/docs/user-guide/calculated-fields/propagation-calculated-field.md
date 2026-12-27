+++
title = "Propagation calculated field"
description = "Copy values of an entity to its parent or its children, for example the state of a machine to its line."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A **Propagation** field copies data of an entity to the entities related to it: up to its parent, or down to its children. Examples: the alarm state of a machine becomes visible on its line; a recipe number set on a line reaches all its machines.

It needs relations between the entities. See [Relations](/docs/user-guide/entities-and-relations/).

## Set it up

1. Open the entity, or its profile, and add a calculated field of the type **Propagation**.
2. Under **Propagation path: related entities**, choose the **Direction**, **Up to parent** or **Down to child**, and the **Relation type**, for example `Contains`.
3. Under **Arguments**, add the keys of the current entity to pass on.
4. Under **Data to propagate**, choose whether the arguments are copied as they are, or a result computed from them.
5. Under **Output**, choose whether the target gets a time series or an attribute.

## Good to know

- The arguments must come from the current entity, and cannot be of the type **Time series rolling**.
- When several children write the same key to one parent, the parent holds the value that came last. For a total or an average over the children, use [related entities aggregation](/docs/user-guide/calculated-fields/related-entities-aggregation-calculated-field/).

## Related

- [Calculated fields](/docs/user-guide/calculated-fields/): arguments, output, reprocessing and debugging
