import math
import random
from fixed_point import FixedPoint

N         = 9
n_samples = 1000
fs        = 100e6

fxp_x   = FixedPoint(8, 7)
fxp_h   = FixedPoint(10, 9)
x_frac  = 7
h_frac  = 9
acc_frac = x_frac + h_frac
y_frac  = 7

taps_flt = [0.0060, -0.0133, -0.0501, 0.2598, 0.5951, 0.2598, -0.0501, -0.0133, 0.0060]
h = [fxp_h.to_int(t) for t in taps_flt]


def bits_signed(value_min, value_max):
    n = 1
    while value_min < -2**(n-1) or value_max > 2**(n-1) - 1:
        n = n + 1
    return n


def fir_direct(x):
    shift_reg = [0]*N
    acc_out = [0]*len(x)
    for i in range(len(x)):
        for j in range(N-1, 0, -1):
            shift_reg[j] = shift_reg[j-1]
        shift_reg[0] = x[i]
        acc = 0
        for j in range(N):
            acc = acc + h[j]*shift_reg[j]
        acc_out[i] = acc
    return acc_out


def fir_folded(x):
    shift_reg = [0]*N
    acc_out = [0]*len(x)
    pre_min = 0
    pre_max = 0
    for i in range(len(x)):
        for j in range(N-1, 0, -1):
            shift_reg[j] = shift_reg[j-1]
        shift_reg[0] = x[i]
        acc = 0
        for j in range(N//2):
            pre = shift_reg[j] + shift_reg[N-1-j]
            pre_min = min(pre_min, pre)
            pre_max = max(pre_max, pre)
            acc = acc + h[j]*pre
        acc = acc + h[N//2]*shift_reg[N//2]
        acc_out[i] = acc
    return acc_out, pre_min, pre_max


def round_and_saturate(acc):
    shift = acc_frac - y_frac
    y = (acc + 2**(shift-1)) >> shift
    saturated = 0
    if y > 127:
        y = 127
        saturated = 1
    if y < -128:
        y = -128
        saturated = 1
    return y, saturated


print("Taps int (10 bits):", h)
print("Sum of taps       :", sum(h), "=", sum(h)/2**h_frac)

prod_bits = 8 + 10
naive_bits = prod_bits + math.ceil(math.log2(N))
pos = 0
neg = 0
for c in h:
    if c > 0:
        pos = pos + c*127
        neg = neg + c*(-128)
    else:
        pos = pos + c*(-128)
        neg = neg + c*127
tight_bits = bits_signed(neg, pos)
print(f"Product           : 8 x 10 bits = {prod_bits} bits")
print(f"Naive accumulator : {prod_bits} + ceil(log2({N})) = {naive_bits} bits")
print(f"Worst case        : [{neg}, {pos}] -> {tight_bits} bits")

worst_x = [0]*N
for j in range(N):
    if h[N-1-j] > 0:
        worst_x[j] = 127
    else:
        worst_x[j] = -128
acc_worst = fir_direct(worst_x)[-1]
print(f"Worst input gives : {acc_worst}")

random.seed(0)
x = [0]*n_samples
for i in range(n_samples):
    wanted     = 0.6*math.sin(2*math.pi*10e6*i/fs)
    interferer = 0.3*math.sin(2*math.pi*45e6*i/fs)
    noise      = 0.03*random.gauss(0, 1)
    x[i] = fxp_x.to_int(wanted + interferer + noise)

acc_d = fir_direct(x)
acc_f, pre_min, pre_max = fir_folded(x)
same = 0
for i in range(n_samples):
    if acc_d[i] == acc_f[i]:
        same = same + 1
print(f"Direct vs folded  : {same}/{n_samples} samples identical")
print(f"Pre-adder range   : [{pre_min}, {pre_max}] -> {bits_signed(pre_min, pre_max)} bits")
print(f"Accumulator seen  : [{min(acc_d)}, {max(acc_d)}] -> {bits_signed(min(acc_d), max(acc_d))} bits")

sat = 0
y = [0]*n_samples
for i in range(n_samples):
    y[i], s = round_and_saturate(acc_d[i])
    sat = sat + s
print(f"Output S(8,7)     : saturations {sat}")
print(f"Multipliers       : direct {N}, folded {N//2 + 1}")
