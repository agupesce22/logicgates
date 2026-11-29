import math
import random
import matplotlib.pyplot as plt

N         = 9
n_samples = 100
fs        = 100e6

taps_lowpass  = [-0.0041, 0.0077, 0.0893, 0.2433, 0.3276, 0.2433, 0.0893, 0.0077, -0.0041]
taps_highpass = [0.0041, -0.0077, -0.0893, -0.2433, 0.6724, -0.2433, -0.0893, -0.0077, 0.0041]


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


random.seed(0)
x = [0]*n_samples
for i in range(n_samples):
    slow  = math.sin(2*math.pi*2e6*i/fs)
    fast  = 0.5*math.sin(2*math.pi*30e6*i/fs)
    noise = 0.1*random.gauss(0, 1)
    x[i]  = slow + fast + noise

y_lowpass  = fir_filter(x, taps_lowpass)
y_highpass = fir_filter(x, taps_highpass)

print(f"Sum of low pass taps  : {sum(taps_lowpass):.4f}")
print(f"Sum of high pass taps : {sum(taps_highpass):.4f}")

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(x, label="Input", alpha=0.4)
plt.plot(y_lowpass, label="Low pass output", linewidth=2)
plt.title("Low pass: keeps the 2 MHz")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(x, label="Input", alpha=0.4)
plt.plot(y_highpass, label="High pass output", linewidth=2)
plt.title("High pass: keeps the 30 MHz")
plt.xlabel("Sample")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("lowpass_vs_highpass.png", dpi=120)
plt.show()
