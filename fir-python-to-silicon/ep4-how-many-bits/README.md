# Episode 4: How many bits?

The same filter, with the taps quantized to every width from 2 to 14 bits, S(B, B-1). Only the taps are quantized, so we see exactly what they do.

## Files

- `fixed_point.py`: the `FixedPoint` class from episode 3.
- `bit_sweep.py`: quantizes the taps at every width and compares against the float filter.

## Run it

```bash
python bit_sweep.py
```

It prints one line per width and saves five plots: `response_low_bits.png`, `taps_by_bits.png`, `effective_taps.png`, `dc_gain_by_bits.png` and `snr_by_bits.png`.

## Results

| Bits | Taps that are not zero | Sum of taps | DC gain error | Response SNR |
|---|---|---|---|---|
| 2 | 3 | 1.5000 | +3.52 dB | 7.1 dB |
| 3 | 3 | 1.0000 | 0.00 dB | 15.3 dB |
| 4 | 3 | 1.1250 | +1.02 dB | 18.8 dB |
| 5 | 5 | 1.0000 | 0.00 dB | 24.4 dB |
| 6 | 5 | 0.9688 | -0.28 dB | 27.8 dB |
| 7 | 7 | 1.0000 | 0.00 dB | 34.6 dB |
| 8 | 9 | 1.0000 | 0.00 dB | 40.1 dB |
| 10 | 9 | 0.9980 | -0.02 dB | 54.9 dB |
| 12 | 9 | 0.9995 | 0.00 dB | 65.0 dB |
| 14 | 9 | 0.9999 | 0.00 dB | 77.7 dB |

## Two regimes

- **Below 8 bits** the small taps round to zero and the sum drifts away from 1. The filter changes shape.
- **From 8 bits on** every tap survives and each extra bit adds about 6 dB of SNR.

A tap survives only if `|h| >= LSB / 2`. The smallest tap, 0.006, needs 8 bits. For the rest of the series we use **10 bits** for the taps.
