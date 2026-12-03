# Episode 1: What is a FIR filter?

▶️ Watch the video: https://youtu.be/xSSfAarJxts

No code in this episode, only the ideas the rest of the series builds on.

- **Intuition:** a moving average. Take the last N samples, add them, divide by N, slide one sample, repeat.
- **The equation:** `y[n] = h0·x[n] + h1·x[n-1] + ... + h(N-1)·x[n-N+1]`. The `h` values are the taps.
- **In hardware:** each delay is a register, each tap is a multiplier, and an adder tree sums the products.
- **What the taps decide:** the circuit is always the same. Low pass, high pass or band pass, only the taps change.
- **The hardware bill:** N multipliers, N-1 adders, N-1 registers, all multiplied by the bit width. Every bit costs area and power.

Next: [Episode 2, the Python model](../ep2-python-model/).
