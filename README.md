# Rain Barrel Balance

[Run the exact comparison](https://estona815.github.io/rain-barrel-balance/exact.html) or open `exact.html` offline. Select **Test a 1 mL shortfall**. The 134.999 L barrel falls short on day three, while 135 L meets demand. The original `index.html` rounds both deficits to zero.

The local demo compares two rain barrels on an identical, editable rainfall and demand sequence. One millimetre of rain on a square metre is one litre before collection losses. Each day it accounts for captured rain, spill, delivered water, unmet demand and remaining storage.

The rain-first day model is a planning illustration. It does not represent hourly rainfall or advise on water treatment. OpenAI Codex designed, implemented and tested this prototype. No third-party assets or services were used.

## Same rainfall, different timing

[Open the lab](https://estona815.github.io/rain-barrel-balance/exact.html) with the defaults. Day one supplies 192 L before spill. Days one through three require 135 L with no further rain. Try 134 and 135 L to see a 1 L shortfall disappear. Select Rain later. Only the rainfall sequence changes. The five-day sum stays at 18 mm, but demand arrives on a dry first day. No empty barrel can cover that day.

## Check the capacity calculation

First check cumulative rain capture against cumulative demand. A deficit at any point makes complete supply impossible even with unlimited storage. Otherwise work backwards from a final reserve of zero. Each day must hold today's demand plus tomorrow's required starting reserve after capture and before withdrawal. Subtract today's capture, flooring at zero, to find today's required starting reserve. The maximum pre-withdrawal requirement is necessary and sufficient. Round it up once to obtain a whole-litre capacity.

Run `node study.cjs` with Node 18+ for an independent forward search over 38,880 synthetic five-day cases. It tries capacities from zero to the entire demand, using integer tenths of a litre. Threshold inputs accept plain nonnegative decimals through six decimal places up to one billion. The old index rounds the daily table to two decimals. The exact comparison retains calculated digits. Neither output establishes performance under actual weather. The original video predates the threshold and rain timing controls.

## Reproduce the browser check

Run these commands in a fresh Python environment from the repository root. The browser loads the local file and goes offline before testing.

```sh
python3 -m pip install playwright==1.60.0
python3 -m playwright install chromium
python3 verify_replay.py
```

The Python check uses decimal arithmetic to track both barrels day by day. It also uses forward simulation and binary search to check the minimum whole-litre capacity independently of the page's backward calculation. An empty barrel with room for all requested water is the upper bound. If it fails, more storage cannot fix the timing.

- The original 102 synthetic sequences cover 602 daily rows.
- Another 135 sequences vary demand by a millionth of a litre around integer values. Two controls cover zero demand and a dry first day.
- Expect 239 capacity decisions and 1,281 daily rows per viewport. Both widths replay the same inputs.

The precision check concerns arithmetic. It says nothing about sensor accuracy or actual water savings. [Try a watering log](https://estona815.github.io/rain-barrel-balance/pilot.html) to see how matching totals can hide two daily errors. The example is synthetic.
