+++
title = "The page of a machine"
description = "Read the health of a machine: the score, what is wrong and where, the time left, the zones of the standard, and the proof in the spectrum."
weight = 153

[extra]
status = "checked"
checked = "4.4.3.30"
+++
{{ video(n="7.4") }}

Open a machine from the **Overview** page. Its page tells you how the machine is, what is wrong, how long you have, and what to do.

## At the top

| You see | It means |
|---|---|
| The number in the ring | The **health**. 100 is as good as new |
| The finding beside it | What is wrong and where, for example the outer race of the bearing at the drive end |
| The time left | When the machine becomes critical if it goes on at this rate |
| **Next step** | What to do about it |

Click the score to see why it is not 100: how many points the vibration takes away, and how many each finding.

## The zones

The bar shows the zones of the vibration standard:

| Zone | Means | Do |
|---|---|---|
| **A** | Like new | Keep running |
| **B** | Fine | Keep running |
| **C** | Not good for long operation | Plan the repair |
| **D** | Damage is likely | Do not wait |

## Where and since when

The drawing of the machine shows each sensor with its value. The bad place has a ring around it.

The trend shows the last 30 days with the critical limit as a red line. A slow rise towards the line is what a bearing fault looks like.

## The proof

Open **Vibration charts**.

- **Spectrum**: how strongly the machine shakes at each frequency. The red lines are the fault frequencies of its bearing. A peak that stands exactly on such a line is the proof: the finding is measured, not guessed. Each small square is one recording; click an older one and compare the height of the peak.
- **Waveform**: each time a ball rolls over the damage, you see a short knock. With **Listen** you can hear it.

See [Vibration analysis](/docs/asset-health/vibration-analysis/) and [Waterfall views](/docs/asset-health/waterfall/).

## The other tabs

| Tab | Shows |
|---|---|
| **Bearings** | Every measuring place with its zone and its findings |
| **Electrical** | For a motor with electrical data: load, current, voltage, power factor and energy cost |
| **Work and history** | The work orders, and what happened to the machine before |
| **Sensors** | Whether the sensors work well, and how full their batteries are |

## Related

- [Work orders](/docs/asset-health/work-orders/)
- [Sensors for asset health](/docs/asset-health/sensors/)
