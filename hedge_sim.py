#!/usr/bin/env python3
"""Simple FX hedge payoff simulator (JPY/USD example).

Compares hedged vs unhedged P&L on a foreign-currency exposure.
A hedge ratio of 1.0 = fully hedged at the forward rate; 0.0 = unhedged.

Usage:
    python hedge_sim.py --exposure 10000 --spot 150 --forward 148 --hedge 0.5 --file jpy_usd.csv
"""
import argparse
import csv
import sys


def simulate(exposure_usd, spot, forward, hedge_ratio, future_spot):
    """Return (unhedged_jpy, hedged_jpy) for one future spot rate."""
    unhedged = exposure_usd * future_spot
    hedged = exposure_usd * ((1 - hedge_ratio) * future_spot + hedge_ratio * forward)
    return unhedged, hedged


def main():
    p = argparse.ArgumentParser(description="FX hedge payoff simulator.")
    p.add_argument("--exposure", type=float, default=10000, help="Exposure in foreign currency (USD)")
    p.add_argument("--spot", type=float, default=150.0, help="Current spot JPY per USD")
    p.add_argument("--forward", type=float, default=148.0, help="Forward rate JPY per USD")
    p.add_argument("--hedge", type=float, default=0.5, help="Hedge ratio 0.0-1.0")
    p.add_argument("--file", help="CSV with column future_spot (one scenario per row)")
    args = p.parse_args()

    if not 0.0 <= args.hedge <= 1.0:
        print("Hedge ratio must be between 0.0 and 1.0")
        sys.exit(1)

    base = args.exposure * args.spot
    scenarios = []
    if args.file:
        with open(args.file, newline="") as f:
            scenarios = [float(r["future_spot"]) for r in csv.DictReader(f)]
    else:
        scenarios = [140.0, 145.0, 150.0, 155.0, 160.0]

    print(f"Exposure: ${args.exposure:,.0f}  Spot: {args.spot}  Forward: {args.forward}  Hedge: {args.hedge:.0%}")
    print(f"Value today: {base:,.0f} JPY\n")
    print(f"{'Future spot':>12}{'Unhedged JPY':>15}{'Hedged JPY':>14}{'Hedge saves':>13}")
    for s in scenarios:
        u, h = simulate(args.exposure, args.spot, args.forward, args.hedge, s)
        print(f"{s:>12.1f}{u:>15,.0f}{h:>14,.0f}{h - u:>13,.0f}")


if __name__ == "__main__":
    main()
