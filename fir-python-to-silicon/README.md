# FIR Filter: From Python to Silicon

A FIR filter built step by step, following the real chip design flow: concept, floating point model, fixed point, architecture, RTL in SystemVerilog, and verification against the model.

| Episode | Topic | Code |
|---|---|---|
| 1 | What a FIR filter is and how its equation becomes a circuit | [ep1-concept](ep1-concept/) · [video](https://youtu.be/xSSfAarJxts) |
| 2 | The Python model: a FIR written with plain loops, in full precision | [ep2-python-model](ep2-python-model/) · [video](https://youtu.be/ySQndoNEzvw) |
| 3 | Fixed point: the same filter in S(8,7), compared against the float model | [ep3-fixed-point](ep3-fixed-point/) |
| 4 | How many bits do the taps need? A sweep from 2 to 14 bits | [ep4-how-many-bits](ep4-how-many-bits/) |
| 5 | Architecture: bit widths, accumulator size and the folded symmetric form | [ep5-architecture](ep5-architecture/) |
| 6 | RTL: the folded filter in flat SystemVerilog | [ep6-rtl](ep6-rtl/) |
| 7 | Verification: RTL vs model, bit-exact | coming soon |

## The filter used across the series

| Parameter | Value |
|---|---|
| Sample rate | 100 MHz (one sample per clock) |
| Cutoff | 30 MHz, low pass |
| Taps | 9, symmetric, sum = 1 |

```python
taps = [0.0060, -0.0133, -0.0501, 0.2598, 0.5951, 0.2598, -0.0501, -0.0133, 0.0060]
```
