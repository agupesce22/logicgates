# Episode 2: The Python model

▶️ Watch the video: https://youtu.be/ySQndoNEzvw

A FIR filter written with plain loops, no scipy or numpy, in full precision floats. Written this way, the code maps line by line to the circuit:

| Code | Hardware |
|---|---|
| `shift_reg` | The registers, the z⁻¹ delay line |
| The shift loop | One clock edge |
| `taps[j]*shift_reg[j]` | The multipliers |
| `acc` | The adder tree |

## Run it

```bash
python fir.py
```

It filters a test signal and saves two plots:

- `frequency_response.png`: the gain from 0 to 50 MHz, computed by hand from the taps
- `input_output.png`: the input and the filtered output

## The test signal

| Component | Frequency | Amplitude |
|---|---|---|
| Wanted signal | 10 MHz | 1.0 |
| Interferer | 45 MHz | 0.5 |
| Gaussian noise | all | σ = 0.1 |

## Taps included

Change the `taps = ...` line to try each one:

| Name | Type | Cutoff | Sum of taps |
|---|---|---|---|
| `taps_lowpass_30mhz` | Low pass | 30 MHz | 1 (DC passes) |
| `taps_lowpass_15mhz` | Low pass | 15 MHz | 1 (DC passes) |
| `taps_highpass_15mhz` | High pass | 15 MHz | 0 (DC is removed) |

The high pass comes from the low pass: flip the sign of every tap and add 1 to the center tap. A high pass is the signal minus what the low pass keeps.

## Low pass vs high pass

```bash
python lowpass_vs_highpass.py
```

The same loop with the two 15 MHz filters, on a slow 2 MHz sine plus a fast 30 MHz interferer plus noise. The low pass keeps the slow sine, the high pass keeps the fast ripple. It saves `lowpass_vs_highpass.png`.

## Results (30 MHz low pass)

| Frequency | Gain |
|---|---|
| 10 MHz | -0.1 dB |
| 30 MHz (cutoff) | -6 dB |
| 45 MHz | -28 dB |

The output is delayed (N-1)/2 = 4 samples: the group delay.

Next: [Episode 3, fixed point](../ep3-fixed-point/).
