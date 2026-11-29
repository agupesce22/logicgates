# Episode 3: Fixed point

The filter from episode 2, with the input, the taps and the output quantized to **S(8,7)**: 8 bits, signed, 7 fractional bits.

| | S(8,7) |
|---|---|
| Resolution (1 LSB) | 2⁻⁷ = 0.0078125 |
| Range | -1 to 0.9921875 |
| Register holds | an integer from -128 to 127 |

## Files

- `fixed_point.py`: the `FixedPoint` class. Rounding (`round` or `trunc`) and overflow (`saturate` or `wrap`), plus a saturation counter.
- `fir_fixed.py`: runs the filter in float and in S(8,7) side by side and compares them.

## Run it

```bash
python fir_fixed.py
```

It prints the SNR of each comparison and saves four plots: `compare_input.png`, `compare_output.png`, `compare_taps.png` and `compare_response.png`.

## Where we quantize

```
x (float) -> Q S(8,7) -> × taps S(8,7) -> Σ full precision -> Q S(8,7) -> y
```

The products and the sum keep every bit, like a wide accumulator in hardware. Only the input, the taps and the output are rounded.

The input amplitudes are scaled to 0.6, 0.3 and 0.03 so the peak (about 0.87) fits in the S(8,7) range. The model counts saturations: 0.

## Results

| Comparison | SNR |
|---|---|
| Input | 46.7 dB |
| Coefficients | 40.1 dB |
| Output | 40.6 dB |
| Frequency response | 40.1 dB |

Taps as stored in the registers (value × 128):

```
[1, -2, -6, 33, 76, 33, -6, -2, 1]
```

The passband is unchanged, but the stopband floor at 50 MHz rises from -37 dB to -30 dB: the smallest taps are now only 1 LSB.
