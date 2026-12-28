import math


class FixedPoint:

    def __init__(self, n_bits, n_frac, signed=True, rounding="round", overflow="saturate"):
        self.n_bits   = n_bits
        self.n_frac   = n_frac
        self.signed   = signed
        self.rounding = rounding
        self.overflow = overflow
        self.scale    = 2**n_frac

        if signed:
            self.min_int = -2**(n_bits-1)
            self.max_int =  2**(n_bits-1) - 1
        else:
            self.min_int = 0
            self.max_int = 2**n_bits - 1

        self.saturations = 0

    def resolution(self):
        return 1/self.scale

    def min_value(self):
        return self.min_int/self.scale

    def max_value(self):
        return self.max_int/self.scale

    def name(self):
        letter = "S" if self.signed else "U"
        return f"{letter}({self.n_bits},{self.n_frac})"

    def to_int(self, x):
        v = x*self.scale

        if self.rounding == "round":
            value = math.floor(v + 0.5)
        else:
            value = math.floor(v)

        if value > self.max_int or value < self.min_int:
            self.saturations = self.saturations + 1
            if self.overflow == "saturate":
                if value > self.max_int:
                    value = self.max_int
                else:
                    value = self.min_int
            else:
                span = 2**self.n_bits
                value = (value - self.min_int) % span + self.min_int

        return value

    def to_float(self, value):
        return value/self.scale

    def quantize(self, x):
        return self.to_float(self.to_int(x))

    def quantize_list(self, values):
        out = [0]*len(values)
        for i in range(len(values)):
            out[i] = self.quantize(values[i])
        return out
