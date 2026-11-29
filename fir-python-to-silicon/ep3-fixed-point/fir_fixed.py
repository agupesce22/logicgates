import math
import random
import matplotlib.pyplot as plt
from fixed_point import FixedPoint

N         = 9
n_samples = 100
fs        = 100e6
fc        = 30e6

fxp = FixedPoint(8, 7, signed=True, rounding="round", overflow="saturate")
print(f"Format {fxp.name()}: resolution {fxp.resolution()}, range [{fxp.min_value()}, {fxp.max_value()}]")


def snr_db(reference, test):
    signal_power = 0
    error_power  = 0
    for i in range(len(reference)):
        signal_power = signal_power + reference[i]*reference[i]
        error = reference[i] - test[i]
        error_power = error_power + error*error
    if error_power == 0:
        return float("inf")
    return 10*math.log10(signal_power/error_power)


def fir_filter(x, taps):
    shift_reg = [0]*len(taps)
    y = [0]*len(x)
    for i in range(len(x)):
        for j in range(len(taps)-1, 0, -1):
            shift_reg[j] = shift_reg[j-1]
        shift_reg[0] = x[i]
        acc = 0
        for j in range(len(taps)):
            acc = acc + taps[j]*shift_reg[j]
        y[i] = acc
    return y


def freq_response(taps, n_points=500):
    freqs     = [0]*n_points
    magnitude = [0]*n_points
    mag_db    = [0]*n_points
    for p in range(n_points):
        f = p*(fs/2)/(n_points-1)
        re = 0
        im = 0
        for k in range(len(taps)):
            angle = 2*math.pi*f*k/fs
            re = re + taps[k]*math.cos(angle)
            im = im - taps[k]*math.sin(angle)
        magnitude[p] = math.sqrt(re*re + im*im)
        freqs[p]     = f/1e6
        mag_db[p]    = 20*math.log10(max(magnitude[p], 1e-12))
    return freqs, magnitude, mag_db


random.seed(0)
x_flt = [0]*n_samples
for i in range(n_samples):
    wanted     = 0.6*math.sin(2*math.pi*10e6*i/fs)
    interferer = 0.3*math.sin(2*math.pi*45e6*i/fs)
    noise      = 0.03*random.gauss(0, 1)
    x_flt[i]   = wanted + interferer + noise

taps_flt = [0.0060, -0.0133, -0.0501, 0.2598, 0.5951, 0.2598, -0.0501, -0.0133, 0.0060]

x_fxp    = fxp.quantize_list(x_flt)
taps_fxp = fxp.quantize_list(taps_flt)

y_flt = fir_filter(x_flt, taps_flt)
y_fxp = fxp.quantize_list(fir_filter(x_fxp, taps_fxp))

freqs, mag_flt, db_flt = freq_response(taps_flt)
freqs, mag_fxp, db_fxp = freq_response(taps_fxp)

snr_input    = snr_db(x_flt, x_fxp)
snr_taps     = snr_db(taps_flt, taps_fxp)
snr_output   = snr_db(y_flt, y_fxp)
snr_response = snr_db(mag_flt, mag_fxp)

print(f"SNR input              : {snr_input:6.2f} dB")
print(f"SNR coefficients       : {snr_taps:6.2f} dB")
print(f"SNR output             : {snr_output:6.2f} dB")
print(f"SNR frequency response : {snr_response:6.2f} dB")
print(f"Saturations            : {fxp.saturations}")
print("Taps float :", taps_flt)
print("Taps fixed :", taps_fxp)
print("Taps int   :", [fxp.to_int(t) for t in taps_flt])

label = fxp.name()

plt.figure(figsize=(10, 5))
plt.plot(x_flt, label="Float", linewidth=2)
plt.plot(x_fxp, label=label, linestyle="--", marker=".")
plt.title(f"Input: float vs {label}   |   SNR = {snr_input:.1f} dB")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.savefig("compare_input.png", dpi=120)

plt.figure(figsize=(10, 5))
plt.plot(y_flt, label="Float", linewidth=2)
plt.plot(y_fxp, label=label, linestyle="--", marker=".")
plt.title(f"Output: float vs {label}   |   SNR = {snr_output:.1f} dB")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.savefig("compare_output.png", dpi=120)

index = list(range(N))
plt.figure(figsize=(10, 5))
plt.stem([k - 0.1 for k in index], taps_flt, linefmt="C0-", markerfmt="C0o", basefmt="k-", label="Float")
plt.stem([k + 0.1 for k in index], taps_fxp, linefmt="C1-", markerfmt="C1s", basefmt="k-", label=label)
plt.title(f"Coefficients: float vs {label}   |   SNR = {snr_taps:.1f} dB")
plt.xlabel("Tap")
plt.ylabel("Value")
plt.legend()
plt.grid(True)
plt.savefig("compare_taps.png", dpi=120)

plt.figure(figsize=(10, 5))
plt.plot(freqs, db_flt, label="Float", linewidth=2)
plt.plot(freqs, db_fxp, label=label, linestyle="--", linewidth=2)
plt.axvline(fc/1e6, color="red", linestyle=":", label="Cutoff 30 MHz")
plt.title(f"Frequency response: float vs {label}   |   SNR = {snr_response:.1f} dB")
plt.xlabel("Frequency [MHz]")
plt.ylabel("Gain [dB]")
plt.ylim(-60, 5)
plt.legend()
plt.grid(True)
plt.savefig("compare_response.png", dpi=120)

plt.show()
