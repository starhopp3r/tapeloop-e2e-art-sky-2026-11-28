# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_enabled_counter(dut):
    dut.clk.value = 0
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    cycle = 0

    async def step(expected, *, before_edge=None):
        nonlocal cycle
        cycle += 1
        await Timer(5, unit="us")
        if before_edge is not None:
            actual = int(dut.uo_out.value)
            assert actual == before_edge, f"cycle {cycle}: count changed before rising edge"
        dut.clk.value = 1
        await Timer(5, unit="us")
        actual = int(dut.uo_out.value)
        assert actual == expected, f"cycle {cycle}: count {actual}, expected {expected}"
        assert int(dut.uio_oe.value) == 0, f"cycle {cycle}: uio pin is driving"
        assert int(dut.uio_out.value) == 0, f"cycle {cycle}: uio_out is not zero"
        dut.clk.value = 0

    await step(0)
    dut.rst_n.value = 1
    for _ in range(3):
        await step(0)

    # Two edges to transfer enable; the third edge is the first increment.
    dut.ui_in.value = 1
    await step(0)
    await step(0)
    for count in range(1, 256):
        await step(count)
    await step(0)
    await step(1)

    # The old enable still applies on the first two edges after switching off.
    dut.ui_in.value = 0
    for expected in (2, 3, 3, 3, 3):
        await step(expected)
    dut.ui_in.value = 1
    for expected in (3, 3, 4):
        await step(expected)

    # Reset wins while counting, but only on a rising edge.
    dut.rst_n.value = 0
    await step(0, before_edge=4)
    dut.rst_n.value = 1
    for expected in (0, 0, 1):
        await step(expected)
