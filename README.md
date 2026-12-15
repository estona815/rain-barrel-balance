# Rain Barrel Balance

Open index.html directly in a browser with balance.js and threshold.js next to it. The local demo compares two rain barrels on an identical, editable rainfall and demand sequence. One millimetre of rain on a square metre is one litre before collection losses. Each day it accounts for captured rain, spill, delivered water, unmet demand and remaining storage.

The rain-first day model is a planning illustration. It does not represent hourly rainfall or advise on water treatment. OpenAI Codex designed, implemented and tested this prototype. No third-party assets or services were used.

## Same rainfall, different timing

[Open the lab](https://estona815.github.io/rain-barrel-balance/) with the defaults. Day one supplies 192 L before spill. Days one through three require 135 L with no further rain. Try 134 and 135 L to see a 1 L shortfall disappear. Select Rain later. Only the rainfall sequence changes. The five-day sum stays at 18 mm, but demand arrives on a dry first day. No empty barrel can cover that day.

## Check the capacity calculation

First check cumulative rain capture against cumulative demand. A deficit at any point makes complete supply impossible even with unlimited storage. Otherwise work backwards from a final reserve of zero. Each day must hold today's demand plus tomorrow's required starting reserve after capture and before withdrawal. Subtract today's capture, flooring at zero, to find today's required starting reserve. The maximum pre-withdrawal requirement is necessary and sufficient. Round it up once to obtain a whole-litre capacity.

Run `node study.cjs` with Node 18+ for an independent forward search over 38,880 synthetic five-day cases. It tries capacities from zero to the entire demand, using integer tenths of a litre. Threshold inputs accept plain nonnegative decimals through six decimal places up to one billion. The daily table uses floating point rounded to two decimals. Neither output establishes performance under actual weather. The original video predates the threshold and rain timing controls.
