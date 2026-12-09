#!/usr/bin/env python3
"""Print the stop level for a long entry at several ATR multiples.

    python3 atr_stop_calculator.py --entry 100 --atr 2.4
    python3 atr_stop_calculator.py --entry 100 --atr 2.4 --mult 1.5 2 2.5

The stop sits below the entry by the multiple times the average true range,
so the distance follows the volatility of the instrument instead of a fixed
percentage. Educational tool, not investment advice.
"""
import argparse


def main():
    ap = argparse.ArgumentParser(description="ATR stop levels for a long entry")
    ap.add_argument("--entry", type=float, required=True, help="entry price")
    ap.add_argument("--atr", type=float, required=True, help="ATR value in price units")
    ap.add_argument(
        "--mult",
        type=float,
        nargs="+",
        default=[1.0, 1.5, 2.0, 2.5, 3.0],
        help="ATR multiples to print (default: 1 1.5 2 2.5 3)",
    )
    args = ap.parse_args()

    if args.entry <= 0 or args.atr <= 0:
        raise SystemExit("entry and ATR must be positive")

    print("Entry {:.4f}   ATR {:.4f}".format(args.entry, args.atr))
    print("")
    print("{:>6}  {:>12}  {:>9}".format("mult", "stop", "distance"))
    for m in args.mult:
        stop = args.entry - m * args.atr
        pct = m * args.atr / args.entry * 100
        flag = "  (below zero)" if stop <= 0 else ""
        print("{:>6.2f}  {:>12.4f}  {:>8.2f}%{}".format(m, stop, pct, flag))


if __name__ == "__main__":
    main()
