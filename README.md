# Market-Making Simulator

Can a market maker earn the spread without holding too much risk? This simulator tests whether **quote skewing** (shifting prices to reduce inventory) helps.

## How it works

Each session has 1,000 rounds. In every round:

1. The market maker quotes a bid and an ask, 0.5 either side of a centre price.
2. The centre is `price - skew * inventory`.
3. A customer may trade on each side, with probability `0.5 * e^(-1.5 * distance)`, where `distance` is how far the quote is from the true price.
4. The true price moves by a normally distributed step (standard deviation 0.1).

Profit is cash plus inventory valued at the final price.

## Running it

Needs Python 3 only, with no extra packages.

```bash
python market_maker_random.py
```

## Results

1,000 sessions per strategy:

| | No skew | Skew 0.05 |
|---|---|---|
| Mean profit | 237.0 | 230.4 |
| Standard deviation of profit | 44.8 | 11.6 |
| Average largest position | 23.5 | 6.5 |

Skewing cut the standard deviation of profit by 74% and lowered mean profit by 3%.

## Limitations

- Customers are never better informed than the market maker.
- There are no competing market makers or transaction costs.
- At most one trade happens per side per round.
- The fill probability follows the exponential form used in the Avellaneda–Stoikov model, but its parameters are assumed rather than estimated from data.

## Possible next steps

- Add informed traders.
- Test different skews, spreads and price volatility.