+++
title = "Script calculated field"
description = "Compute one or more values with a Rhai script: conditions, several results, averages over the last minutes."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="5.4") }}

A **Script** calculated field runs a short Rhai script. Use it when an expression is not enough: for a condition, for several results at once, or for values over the last minutes.

## Example: a state and a margin

Arguments: `t`, the **Latest telemetry** of `temperature`.

```rhai
let state = if t > 80 { "hot" } else { "ok" };
#{state: state, margin: 80 - t}
```

The script ends with a map. Each entry becomes one key of the output. With `{"temperature": 86}` the device gets `state` = `hot` and `margin` = `-6`.

A Script field has no **Output key**: the names come from the script.

## Example: average over the last ten minutes

Add a second argument:

| Setting | Value |
|---|---|
| **Argument name** | `hist` |
| **Argument type** | **Time series rolling** |
| **Time series key** | `temperature` |
| **Time window** | 10 minutes |
| **Max values** | 100 |

```rhai
#{avg10: hist.mean(), max10: hist.max(), samples: hist.count()}
```

A rolling argument holds the values of the time window. `mean()`, `min()`, `max()`, `sum()`, `median()`, `std()` and `count()` work on it.

## Test before you save

**Test script function** opens the editor with a field for each argument. Type values, run the script and look at the result. Later, **Test with this message** in the debug events runs the script again with the values of a real calculation.

## Good to know

- The script runs when any of its arguments gets a new value.
- A whole number divided by a whole number stays whole. Write `80.0` when you want decimals.
- Return only the keys you want to save. A key you leave out is not written this time.
- See [Script language (Rhai)](/docs/user-guide/rhai/) for the language.

## Related

- [Calculated fields](/docs/user-guide/calculated-fields/): arguments, output, reprocessing and debugging
