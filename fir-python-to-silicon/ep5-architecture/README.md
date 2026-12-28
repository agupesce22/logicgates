# Episode 5: Architecture

The filter as hardware: how wide every wire is, and how symmetry turns 9 multipliers into 5. Everything here is integer math, exactly what the RTL will compute.

| Signal | Format | Bits |
|---|---|---|
| Input sample | S(8,7) | 8 |
| Tap | S(10,9) | 10 |
| Product | S(18,16) | 18 |
| Pre-adder (folded) | sum of two samples | 9 |
| Accumulator | S(18,16) | 18 |
| Output | S(8,7), rounded and saturated | 8 |

## Files

- `fixed_point.py`: the `FixedPoint` class from episode 3.
- `fir_arch.py`: integer model of the direct form and the folded form, with the accumulator width check.

## Run it

```bash
python fir_arch.py
```

## Accumulator width

- Textbook rule: 18 + ceil(log2 9) = **22 bits**, for any taps.
- With our taps, the worst input (every sample at full scale with the sign of its tap) gives a sum in [-82238, 81727], which fits in **18 bits**.
- The test signal uses 17 bits.

## Symmetry

The taps are symmetric (h0 = h8, h1 = h7, h2 = h6, h3 = h5), so

```
h0*x0 + h0*x8 = h0*(x0 + x8)
```

| | Direct | Folded |
|---|---|---|
| Multipliers | 9 (8 x 10 bits) | 5 (9 x 10 bits) |
| Adders | 8 | 4 pre-adders + 4 |
| Registers | 8 x 8 bits | 8 x 8 bits |

Both forms give the same accumulator value on every sample.

## Output

```
y = sat((acc + 2**8) >> 9)
```

Drop 9 fractional bits with rounding, then clamp to -128..127. The worst case (1.25) does not fit in S(8,7), so the hardware saturates instead of wrapping. With the test signal: 0 saturations.
