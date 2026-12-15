import math
import matplotlib.pyplot as plt
from fixed_point import FixedPoint

fs = 100e6
taps = [0.0060, -0.0133, -0.0501, 0.2598, 0.5951, 0.2598, -0.0501, -0.0133, 0.0060]


def freq_response(h, n_points=501):
    freqs = []
    gains = []
    for i in range(n_points):
        f = i * (fs / 2) / (n_points - 1)
        re = 0.0
        im = 0.0
        for k in range(len(h)):
            re += h[k] * math.cos(2 * math.pi * f * k / fs)
            im -= h[k] * math.sin(2 * math.pi * f * k / fs)
        freqs.append(f)
        gains.append(math.sqrt(re * re + im * im))
    return freqs, gains


def to_db(values):
    return [20 * math.log10(max(v, 1e-12)) for v in values]


def snr_db(reference, test):
    signal = 0.0
    noise = 0.0
    for a, b in zip(reference, test):
        signal += a * a
        noise += (a - b) ** 2
    return 10 * math.log10(signal / noise)


def quantize_taps(n_bits):
    fxp = FixedPoint(n_bits, n_bits - 1)
    return fxp.quantize_list(taps)


freqs, gain_float = freq_response(taps)
freqs_mhz = [f / 1e6 for f in freqs]

bits = list(range(2, 15))
nonzero = []
dc_gain_db = []
snr = []

print("bits  taps  sum      dc gain   snr")
for n_bits in bits:
    q = quantize_taps(n_bits)
    _, gain_q = freq_response(q)
    n = sum(1 for v in q if v != 0)
    total = sum(q)
    g = 20 * math.log10(abs(total))
    s = snr_db(gain_float, gain_q)
    nonzero.append(n)
    dc_gain_db.append(g)
    snr.append(s)
    print(f"{n_bits:4d}  {n:4d}  {total:.4f}  {g:+.2f} dB  {s:5.1f} dB")

smallest = min(abs(v) for v in taps)
n_bits = 2
while FixedPoint(n_bits, n_bits - 1).resolution() / 2 > smallest:
    n_bits += 1
print(f"Smallest tap {smallest} survives from {n_bits} bits")

plt.figure(figsize=(10, 6))
plt.plot(freqs_mhz, to_db(gain_float), "k--", linewidth=2, label="Float")
for n_bits in [2, 3, 4, 6]:
    _, gain_q = freq_response(quantize_taps(n_bits))
    plt.plot(freqs_mhz, to_db(gain_q), label=f"{n_bits} bits")
plt.axvline(30, color="gray", linestyle=":")
plt.ylim(-60, 5)
plt.xlabel("Frequency [MHz]")
plt.ylabel("Gain [dB]")
plt.title("Frequency response with few bits")
plt.legend()
plt.grid(True)
plt.savefig("response_low_bits.png")

fig, axs = plt.subplots(2, 4, figsize=(14, 7), sharey=True)
sets = [("Float", taps)] + [(f"{b} bits", quantize_taps(b)) for b in [2, 3, 4, 5, 6, 7, 8]]
for ax, (name, h) in zip(axs.flat, sets):
    ax.stem(range(len(h)), h)
    n = sum(1 for v in h if v != 0)
    ax.set_title(f"{name}: {n} taps")
    ax.grid(True)
fig.tight_layout()
fig.savefig("taps_by_bits.png")

plt.figure(figsize=(10, 6))
plt.bar(bits, nonzero)
plt.xlabel("Bits per tap")
plt.ylabel("Taps that are not zero")
plt.title("Taps that reach the chip")
plt.grid(True, axis="y")
plt.savefig("effective_taps.png")

plt.figure(figsize=(10, 6))
plt.bar(bits, dc_gain_db)
plt.xlabel("Bits per tap")
plt.ylabel("Gain error at DC [dB]")
plt.title("The taps stop summing to 1")
plt.grid(True, axis="y")
plt.savefig("dc_gain_by_bits.png")

plt.figure(figsize=(10, 6))
plt.plot(bits, snr, "o-")
plt.xlabel("Bits per tap")
plt.ylabel("SNR of the frequency response [dB]")
plt.title("Each bit buys about 6 dB")
plt.grid(True)
plt.savefig("snr_by_bits.png")

plt.show()
