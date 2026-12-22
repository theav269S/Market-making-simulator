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
    biggest = 0
    for _ in range(STEPS):
        center = price - (skew * inv)
        bid = center - HALF_SPREAD
        ask = center + HALF_SPREAD

        if random.random() < fill_chance(price - bid):
            inv += 1
            cash -= bid
        if random.random() < fill_chance(ask - price):
            inv -= 1
            cash += ask
        price += random.gauss(0, SD)
        biggest = max(biggest, abs(inv))

    net = cash + inv * price
    return net, biggest

def std_dev(values):
    avg = np.mean(values)
    return np.mean([(v-avg)**2 for v in values])**0.5

for skew in [0.0,0.05]:
    revs, positions = [],[]
    for seed in range(RUNS):
        rev, biggest = run_once(skew, seed)
        revs.append(rev)
        positions.append(biggest)

    print(f"Skew: {skew}")
    print(f"Mean revenue:{np.mean(revs):.2f}")
    print(f"Std revenue: {std_dev(revs):.2f}")
    print(f"Avg largest position: {np.mean(positions):.0f}")
