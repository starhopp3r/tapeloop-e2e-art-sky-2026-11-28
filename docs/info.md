<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

The eight `count[0]` through `count[7]` outputs show the count in binary, with `count[0]` the least significant bit. When `enable` is high, the counter advances by one per rising clock edge and wraps from 255 to 0. When `enable` is low, it holds its count. A clean enable change takes effect on the third rising edge, counting the first edge that samples the new level. Holding reset low through a rising edge clears the count and the sampled enable state, even while `enable` is high.

## How to test

1. Set the demo-board clock to **1 Hz** and set `enable` (`ui[0]`) low. Hold reset low through at least one rising edge, then release it. All eight count LEDs should stay off.
2. Set `enable` high. Starting at the first edge that samples enable high, expect counts of 0, 0, then 1 on three successive rising edges. After that, watch the LEDs advance once per second in binary.
3. Set `enable` low. After two more increments from the first edge that samples low, the count should hold starting at the third edge. Set `enable` high again to resume from the held count after the same sampling delay.
4. While counting, assert reset through a rising edge to return to 0. If left enabled with reset released, 255 is followed by 0 on the next count edge.

## External hardware

None. Use the demo board’s input controls and output LEDs.
