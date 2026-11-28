# Currency Hedge Simulator

You hold USD and the yen moves — how much does a forward hedge actually
protect you? This CLI compares **hedged vs unhedged** JPY value across
future spot-rate scenarios.

## Idea

- Unhedged value = exposure x future spot
- Hedged value = exposure x ((1 - ratio) x future spot + ratio x forward)
- Hedge ratio 1.0 = fully locked at the forward rate; 0.0 = no hedge at all.

## Usage

```bash
# Default scenarios (140-160 JPY/USD), $10,000 exposure, 50% hedged
python hedge_sim.py

# Your own scenarios from jpy_usd.csv (column: future_spot)
python hedge_sim.py --exposure 50000 --spot 151 --forward 149 --hedge 0.75 --file jpy_usd.csv
```

`jpy_usd.csv` holds five sample JPY/USD scenarios. Python standard library
only — no dependencies.
