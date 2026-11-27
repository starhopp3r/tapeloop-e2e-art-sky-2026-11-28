# 8-bit counter

An 8-bit counter that increments on each rising clock edge while enabled and shows its count on eight outputs.

On the demo board, the eight output LEDs show the count in binary.

## Pinout

| Verilog port bit | info.yaml pin | Label | Direction | Meaning |
| --- | --- | --- | --- | --- |
| `clk` | — | — | Input | Rising-edge clock |
| `rst_n` | — | — | Input | Active-low synchronous reset |
| `ui_in[0]` | `ui[0]` | `enable` | Input | High to run, low to pause after sampling delay |
| `uo_out[0]` | `uo[0]` | `count[0]` | Output | Count bit 0 (weight 1) |
| `uo_out[1]` | `uo[1]` | `count[1]` | Output | Count bit 1 (weight 2) |
| `uo_out[2]` | `uo[2]` | `count[2]` | Output | Count bit 2 (weight 4) |
| `uo_out[3]` | `uo[3]` | `count[3]` | Output | Count bit 3 (weight 8) |
| `uo_out[4]` | `uo[4]` | `count[4]` | Output | Count bit 4 (weight 16) |
| `uo_out[5]` | `uo[5]` | `count[5]` | Output | Count bit 5 (weight 32) |
| `uo_out[6]` | `uo[6]` | `count[6]` | Output | Count bit 6 (weight 64) |
| `uo_out[7]` | `uo[7]` | `count[7]` | Output | Count bit 7 (weight 128) |

`ena` and `ui[7:1]` are ignored. All eight `uio[7:0]` pins are unused inputs, with `uio_oe` and `uio_out` both tied to zero; no bidirectional pin drives the board.

## Interface

On any rising edge with `rst_n` low, clear the count and both enable sampling registers to zero, regardless of enable. Otherwise, increment the count by one if the synchronized enable was high immediately before the edge; if it was low, hold the previous count. Incrementing 255 wraps to 0. The eight outputs always show the stored count.

## Timing

- Demo-board run clock: `clock_hz: 1` in `info.yaml`. Each enabled step takes one rising edge, so the count advances once per second and wraps every 256 seconds during continuous counting.
- Layout timing target: `CLOCK_PERIOD` stays at 20 ns in the layout flow configuration (`config.json`). This is a target to verify, not the board clock or a measured limit.
- Hold reset low through at least one rising edge. For controlled tests, change reset away from rising edges.
- The board switch can change between clock edges. Two registers sample `enable`; if a clean change is first sampled at edge 1, edge 2 transfers it to the second register, and edge 3 is the first count edge affected. The same delay applies when pausing. The switch is not debounced.

## Tile budget

Use the existing `1x1` tile in `info.yaml`. The design only needs an eight-bit counter, two enable sampling registers, and a small amount of logic. Actual area and fit are measured after hardening.

## Verification plan

Drive the top module’s pins through the template’s cocotb testbench and check after the outputs settle on each rising edge. Change test inputs away from the rising edge to make sampling deterministic.

1. Hold `rst_n` low through one rising edge and check for 0. Release reset with enable low and check that the count stays at 0 for three edges.
2. Raise enable. Expect 0, 0, then 1 on the next three rising edges. Keep enable high and check every step from 2 through 255, then 0, then 1.
3. Lower enable at count 1. Expect 2, 3, then 3 on the next three rising edges, and 3 on two more edges. Raise enable and expect 3, 3, then 4.
4. With enable still high and count at 4, hold reset low through a rising edge and expect 0, not 5. Release reset with enable still high and expect 0, 0, then 1, showing that reset also cleared both sampling registers.
5. Check `uio_oe` and `uio_out` are zero throughout. Repeat the same pin-driven tests in the gate-level simulation after hardening.

Digital simulation checks the sampling delay but does not model physical switch bounce or metastability.

## Out of scope

No switch debouncing, decimal display decoding, or external hardware.

## Decisions and assumptions

- **Agreed — Counting:** Increment by one per rising `clk` edge when the synchronized enable is high; otherwise hold. Wrap from 255 to 0 because the count is eight bits.
- **Agreed — Reset:** A rising `clk` edge with `rst_n` low clears the count and both enable registers to 0, taking priority over counting. Use the board’s reset pin; ignore the separate Tiny Tapeout `ena` signal.
- **Agreed — Pins:** Active-high `enable` stays on `ui[0]`; count bit n drives `uo[n]`, with bit 0 least significant, so the demo-board LEDs show the count in binary. Ignore `ui[7:1]`; all eight `uio` pins are unused inputs (`uio_oe = 0`, `uio_out = 0`). No add-on hardware is needed.
- **Agreed — Enable sampling:** Use two clocked registers because a board switch can change between edges. Counting uses the second register’s pre-edge value, so a clean change first sampled on one rising edge affects counting on the third rising edge, counting the sampling edge as the first. No debounce is needed for a steady run/pause control rather than a one-press-one-count button.
- **Agreed — Demo clock:** `clock_hz: 1` gives one step per second while enabled so the LED pattern is easy to follow.
- **Agreed — Layout timing:** Keep the template’s `CLOCK_PERIOD` of 20 ns as a separate layout timing target; it does not set the demo clock.
- **Agreed — Tile budget:** Keep the existing 1x1 tile for this small counter.
- **Agreed — Verification:** Drive only the top-level pins, as on the board. Check reset to 0 even while enabled and nonzero, disabled hold at 0, enable and pause latency (effect on the third rising edge), one increment per enabled edge through 255 → 0, a nonzero hold over multiple edges, and resumption from the held value. Verify `uio_oe` and `uio_out` stay zero.
