+++
title = "Units and unit conversion"
description = "Show a value in the unit the reader is used to: the unit system of the user, and conversion from the unit the machine sends."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
A machine sends a temperature in °C. A user in another country wants to read °F. SENTIENT IIoT converts on the screen; the stored value stays as it was sent.

## The unit system of a user

Each user chooses a **Unit system** in the **Profile**:

| Unit system | Shows |
|---|---|
| **Auto** | What fits the language and region of the browser |
| **Metric** | Metres, kilograms, °C, bar |
| **Imperial** | Feet, pounds, °F, psi |
| **Hybrid** | A mix that is usual in some regions |

## Tell a widget what the value is

1. Edit the widget and open the **Units** field of the value (of the widget, or of one data key).
2. Pick the unit from the list. It is sorted by kind: length, mass, temperature, pressure, flow, energy and so on.
3. Click **Set unit conversion** and switch on **Enable unit conversion**.
4. Set the **Source unit** (the unit of the stored value), and the **Target metric unit**, **Target imperial unit** and **Target hybrid unit**.

From then on each user reads the value in their own unit system, with the right symbol.

Without conversion, the unit is only a text beside the number.

## Good to know

- Converted values keep the number of decimals of the widget. Look at the result once: 21.5 °C is 70.7 °F.
- Limits and colour ranges of a widget are in the unit that is shown, not in the one that is stored.
- Calculated fields and rule chains work with the stored value. Conversion is for screens.
- In your own widget code, `ctx.unitService` converts in the same way.

## Related

- [Data key settings](/docs/user-guide/ui/advanced-data-key-configuration/)
