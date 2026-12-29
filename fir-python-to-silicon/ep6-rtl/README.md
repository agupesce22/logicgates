# Episode 6: RTL

The folded filter from episode 5, in flat SystemVerilog. No loops, no functions, no generate blocks: every register and every width is written out.

## File

- `fir_folded.sv`: one sample in and one sample out per clock.

## Datapath

| Signal | Bits | Line |
|---|---|---|
| `x0` … `x8` | 8 | delay line, `always_ff` |
| `pre0` … `pre3` | 9 | `pre0 = x0 + x8`, … |
| `p0` … `p3` | 19 | `p0 = pre0 * H0`, … |
| `p4` | 18 | `p4 = x4 * H4` |
| `acc` | 18 | sum of the five products |
| `y_out` | 8 | round, shift by 9, saturate, register |

Taps as integers, S(10,9): `H0 = 3`, `H1 = -7`, `H2 = -26`, `H3 = 133`, `H4 = 305`.

## Timing

`x_in` is captured into `x0` on one clock edge and the result reaches `y_out` on the next one: one clock of latency.

## Things that break bit exactness

| Mistake | Wrong samples out of 1545 |
|---|---|
| Taps declared without `signed` | 1525 |
| No `+256` before the shift (truncation) | 773 |
| 8-bit pre-adder | 636 |
| Wrap instead of saturate | 5 |

The testbench that checks this against the Python model comes in episode 7.
