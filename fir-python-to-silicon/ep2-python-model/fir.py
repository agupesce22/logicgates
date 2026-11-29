import math
import random
import matplotlib.pyplot as plt

N         = 9
n_samples = 100
fs        = 100e6
fc        = 30e6

taps_lowpass_30mhz  = [0.0060, -0.0133, -0.0501, 0.2598, 0.5951, 0.2598, -0.0501, -0.0133, 0.0060]
taps_lowpass_15mhz  = [-0.0041, 0.0077, 0.0893, 0.2433, 0.3276, 0.2433, 0.0893, 0.0077, -0.0041]
taps_highpass_15mhz = [0.0041, -0.0077, -0.0893, -0.2433, 0.6724, -0.2433, -0.0893, -0.0077, 0.0041]

taps = taps_lowpass_30mhz

random.seed(0)
x = [0]*n_samples
for i in range(n_samples):
    wanted     = math.sin(2*math.pi*10e6*i/fs)
    interferer = 0.5*math.sin(2*math.pi*45e6*i/fs)
    noise      = 0.1*random.gauss(0, 1)
    x[i]       = wanted + interferer + noise

shift_reg = [0]*N
y = [0]*n_samples

for i in range(n_samples):
    for j in range(N-1, 0, -1):
        shift_reg[j] = shift_reg[j-1]
    shift_reg[0] = x[i]
    acc = 0
    for j in range(N):
        acc = acc + taps[j]*shift_reg[j]
    y[i] = acc

n_points = 500
freqs  = [0]*n_points
mag_db = [0]*n_points

for p in range(n_points):
    f = p*(fs/2)/(n_points-1)
    re = 0
    im = 0
    for k in range(N):
        angle = 2*math.pi*f*k/fs
        re = re + taps[k]*math.cos(angle)
        im = im - taps[k]*math.sin(angle)
    magnitude = math.sqrt(re*re + im*im)
    freqs[p]  = f/1e6
    mag_db[p] = 20*math.log10(max(magnitude, 1e-12))

plt.figure(figsize=(10, 5))
plt.plot(freqs, mag_db, linewidth=2)
plt.axvline(fc/1e6, color="red", linestyle="--", label="Cutoff 30 MHz")
plt.axhline(-6, color="gray", linestyle=":", label="-6 dB")
plt.xlabel("Frequency [MHz]")
plt.ylabel("Gain [dB]")
plt.title("Frequency response")
plt.ylim(-60, 5)
plt.legend()
plt.grid(True)
plt.savefig("frequency_response.png", dpi=120)

plt.figure(figsize=(10, 5))
plt.plot(x, label="Input", alpha=0.6)
plt.plot(y, label="Output", linewidth=2)
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.title("Input and output")
plt.legend()
plt.grid(True)
plt.savefig("input_output.png", dpi=120)

plt.show()
