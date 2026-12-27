+++
title = "Simple calculated field"
description = "Compute one value from others with an arithmetic expression: unit conversions, ratios, differences."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="5.1") }}

A **Simple** calculated field computes one value with one arithmetic expression. It runs each time one of its inputs gets a new value.

## Example: Fahrenheit to Celsius

1. Open the device or, better, its device profile, and the tab **Calculated fields**. Click the plus and choose **Create new calculated field**.
2. Give it a name and choose the type **Simple**.
3. Under **Arguments**, click **Add argument**:

| Setting | Value |
|---|---|
| **Argument name** | `t` |
| **Argument type** | **Latest telemetry** |
| **Time series key** | `temperature` |

4. As expression, type:

```text
(t - 32) / 1.8
```

5. Under **Output**, choose **Time series** as **Output type**, `temperatureC` as **Output key** and `1` for **Decimals by default**.
6. Add the field.

When the device now sends `{"temperature": 86}`, it also gets `temperatureC` = 30.0.

## More examples

| Value | Arguments | Expression |
|---|---|---|
| Flow per ampere of a pump | `flow`, `current` | `flow / current` |
| Temperature difference over a heat exchanger | `inlet`, `outlet` | `outlet - inlet` |
| Apparent power of a three-phase motor in kVA | `u`, `i` | `sqrt(3) * u * i / 1000` |
| Filling of a tank in percent | `level`, and the attribute `height` | `level / height * 100` |

## What an expression may hold

- The names of the arguments, numbers, `+ - * / % ^` and brackets.
- Functions such as `abs`, `sqrt`, `pow`, `min`, `max`, `round`, `floor`, `ceil`, `ln`, `log`, `exp`, `sin`, `cos`, `tan`.
- The constants `PI` and `E`.

For a condition, more than one result, or values over a time, use a [Script](/docs/user-guide/calculated-fields/script-calculated-field/) field.

## Good to know

- The field computes only when every argument has a value. Give an argument a **Default value** if its key may be missing.
- An argument can come from another entity, for example a limit stored as an attribute of the customer.
- A Simple field cannot use a **Time series rolling** argument.

## Related

- [Calculated fields](/docs/user-guide/calculated-fields/): arguments, output, reprocessing and debugging
