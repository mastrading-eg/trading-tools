# Free trading tools

Three small tools for planning a trade and writing it down. No account, no install, no tracking. The calculator is a single HTML file that runs in the browser, offline.

Live page: **https://mastrading-eg.github.io/trading-tools/tools/position-size-calculator.html**

## 1. Position size calculator

[`tools/position-size-calculator.html`](tools/position-size-calculator.html)

Open the file in any browser, on a phone or a computer. Enter the account size, the percentage you are willing to risk on the trade, the entry price and the stop price. It returns the number of shares, the value of the position and its share of the account.

The same page has a second box that turns an ATR value into a stop price: entry minus the multiple times the average true range.

Why size from the stop: a fixed number of shares risks a different amount of money on every trade. Sizing from the distance to the stop makes every trade risk the same fraction of the account, so one bad trade cannot undo ten good ones.

## 2. ATR stop calculator

[`tools/atr_stop_calculator.py`](tools/atr_stop_calculator.py)

```bash
python3 tools/atr_stop_calculator.py --entry 100 --atr 2.4
python3 tools/atr_stop_calculator.py --entry 100 --atr 2.4 --mult 1.5 2 2.5
```

Prints the stop level and the distance for each ATR multiple. Python 3, standard library only.

## 3. Trade journal template

[`tools/trade-journal.csv`](tools/trade-journal.csv)

A CSV with the columns that make a journal useful later: date, symbol, direction, entry, stop, exit, size, risk percent, result, setup and a note. Open it in Excel, Google Sheets or Numbers, delete the two example rows and keep going.

A journal is worth keeping only if it records the stop at the time of entry. Without it, the numbers cannot be checked afterwards.

## License

MIT.

## Links

- Trading indicator for TradingView: https://github.com/mastrading-eg/tradingview-20-10-atr
- More tools and templates: https://payhip.com/MASTrading
