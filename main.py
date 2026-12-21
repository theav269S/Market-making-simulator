import numpy as np
import random

STEPS = 1000
RUNS = 1000
SD = 0.1
HALF_SPREAD = 0.5

def fill_chance(distance):
    return min(1.0, 0.5 * np.exp(-1.5 * distance))

def run_once(skew, seed):
    random.seed(seed)
    price, cash, inv = 100.0, 0.0, 0
    for _ in range(STEPS):
        center = price - (skew * inv)
        bid = center - HALF_SPREAD
        ask = center + HALF_SPREAD