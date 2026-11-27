/*
 * Copyright (c) 2024 Your Name
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

// Silicon art, added by TapeLoop's /chip-art: the art's macro, which has no logic.
(* blackbox *) (* keep *)
module tt_um_starhopp3r_counter_sky_art ();
endmodule

module tt_um_starhopp3r_counter_sky (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  reg       enable_meta;
  reg       enable_sync;
  reg [7:0] count;

  always @(posedge clk) begin
    if (!rst_n) begin
      enable_meta <= 1'b0;
      enable_sync <= 1'b0;
      count       <= 8'd0;
    end else begin
      // Sample the board switch; count uses the previous synchronized value.
      enable_meta <= ui_in[0];
      enable_sync <= enable_meta;
      if (enable_sync)
        count <= count + 8'd1;
    end
  end

  assign uo_out  = count;
  assign uio_out = 8'd0;
  assign uio_oe  = 8'd0;

  wire _unused = &{ena, ui_in[7:1], uio_in, 1'b0};


    // Silicon art, added by TapeLoop's /chip-art.
    (* keep *)
    tt_um_starhopp3r_counter_sky_art art_0 ();
endmodule
