import numpy as np

np.random.seed(100)
Z = np.random.randint(10, size=10)
print("array:", Z)

WINDOW = 3

# Way 1: convolution with [1/3, 1/3, 1/3]; mode='valid' keeps only full windows
moving_avg = np.convolve(Z, np.ones(WINDOW) / WINDOW, mode='valid')
print("moving average:", np.round(moving_avg, 2))

# Way 2: cumulative sums. Sum of window = cumsum[i + 3] - cumsum[i]
cs = np.cumsum(Z, dtype=float)
cs[WINDOW:] = cs[WINDOW:] - cs[:-WINDOW]
moving_avg2 = cs[WINDOW - 1:] / WINDOW
print("same with cumsum:", np.round(moving_avg2, 2))
