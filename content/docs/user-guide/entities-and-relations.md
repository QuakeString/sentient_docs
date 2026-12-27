+++
title = "Entities and relations"
description = "The things SENTIENT IIoT knows, such as devices, assets and customers, and how relations build a plant model from them."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="2.10") }}

## Entities

Everything you work with in SENTIENT IIoT is an **entity**:

| Entity | Is |
|---|---|
| **Device** | Something that sends data: a PLC, a meter, a sensor |
| **Asset** | Something that has data but does not send it itself: a plant, a line, a machine, a tank |
| **Entity view** | A limited view of a device or an asset, to share part of it |
| **Customer** | A company or a department that sees only what is assigned to it |
| **User** | A person who signs in |
| **Dashboard** | A screen |
| **Tenant** | The whole organisation, with everything above |

Devices and assets have a **profile**, which holds what all of one kind share: alarm rules, calculated fields, the rule chain. See [Device profiles](/docs/user-guide/device-profiles/) and [Asset profiles](/docs/user-guide/asset-profiles/).

Every entity can have [attributes](/docs/user-guide/attributes/) and [telemetry](/docs/user-guide/telemetry/), also an asset: the total power of a line is telemetry of the line.

![The Relations tab of an asset: the areas the plant contains](/images/st/asset-relations.webp)

## Relations

A **relation** links two entities, with a direction and a type:

```text
Plant  --Contains-->  Line 1  --Contains-->  Press 3  --Contains-->  Temperature sensor
```

The usual types are **Contains** (a line contains its machines) and **Manages**. You can type any other name.

## Add a relation

1. Open an entity and its tab **Relations**.
2. Choose the **Direction**: **Outbound relations** go from this entity to others, **Inbound relations** come from others to this one.
3. Click **Add relation**, choose the **Relation type** and the entity on the other side.

For many entities at once, the [import](/docs/user-guide/bulk-provisioning/) is quicker.

## What relations are used for

- **Dashboards**: an alias such as "all devices below this line" follows the relations, so one dashboard serves every line. See [Dashboards](/docs/user-guide/dashboards/).
- **Calculated fields**: the total over all machines of a line, or a value passed from a machine to its line. See [Related entities aggregation](/docs/user-guide/calculated-fields/related-entities-aggregation-calculated-field/).
- **Rule chains**: read an attribute of the parent, or send a message on to it.
- **Navigation**: the plant tree on the left of a dashboard is built from them.

## Good to know

- A device created by a gateway gets a relation from the gateway to the device by itself.
- Relations do not give rights. What a user may see is decided by customers, groups and [roles](/docs/administration/roles/).
- Deleting an entity deletes its relations.
