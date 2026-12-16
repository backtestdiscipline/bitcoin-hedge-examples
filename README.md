# Can a hedge run out of collateral while it’s still worth $200?

Yes. The venue holding the short can’t use the gain on a coin sitting in a separate wallet. Try changing **one price** between reducing the short and depositing the proceeds. Both runs show the same portfolio value, but only one reaches the deposit.

These are offline Python examples with invented numbers. No market data, packages, account, API key or network connection required. Use Python 3.9 or later from this directory.

```sh
python3 collateral.py 160
python3 collateral.py 220
```

## Follow the cash

Start with one coin bought for $100 and a matching short backed by another $100. When the coin reaches $160, sell a quarter of it and reduce the short by the same amount at that price. The $40 sale proceeds are in transit. The two runs differ only in the price just before the deposit.

| At the margin check | Price stays at $160 | Price jumps to $220 |
| --- | ---: | ---: |
| Remaining 0.75 coin | $120 | $165 |
| Sale proceeds in transit | $40 | $40 |
| Short equity | $40 | −$5 |
| **Combined mark** | **$200** | **$200** |
| Short equity after deposit | $80 | Stopped before deposit |

Closing a quarter of the short realizes a $15 loss, leaving $85 of posted cash. The remaining short has an unrealized loss of `0.75 × (price − 100)`. At $220 that loss is $90. Booking the pending $40 first would turn a **−$5** short into an apparent **+$35** and hide the failure.

[collateral.py](collateral.py) checks for nonpositive short equity before the deposit. This deliberately simple boundary is not a venue’s liquidation rule. Maintenance, fees and intrastep price moves could stop a real position earlier. The combined mark is not a liquidation payout. The two legs change size at the same price here, so there’s no loss from being temporarily unmatched.

## Three more checks

### How much did turnover cost?

```sh
python3 turnover.py --carry-pct 1.2 --cycles 10 --fee-bp 15 --share-pct 50
```

Enter total funding less borrowing over the period as a **percentage of fixed dollar short notional**. Count complete round trips, with the combined fees for both legs in basis points per round trip. One basis point is 0.01%. The short here is half the starting capital.

Ten trips cost 1.50% of the short. Subtract that from 1.20% carry and the result is −0.30% of the short, or −0.15% of starting capital. [turnover.py](turnover.py) uses simple sums. It doesn’t check whether a wallet could afford all those trades, model price P&L or infer how often a signal occurs.

### Does reducing a short add equity?

```sh
python3 transfer.py
```

[transfer.py](transfer.py) makes two quarter cuts at invented prices. At a fixed price, realizing part of the loss doesn’t change short equity. **Depositing the proceeds** changes it. Two reductions leave `0.75 × 0.75 = 0.5625` of the original units. Unlike the first example, the price does not move during each transfer. See [expected output](transfer.txt).

### Is the premium large enough to trade?

```sh
python3 threshold.py
```

[threshold.py](threshold.py) compares a perpetual bid with a spot ask. All terms below are in basis points:

```text
adjusted premium = 10,000 × (perpetual bid − spot ask) / perpetual bid + 5
cost = 2 × (7 + 4.5) + 4 × 2 + spot spread + perpetual spread
```

The five-point adjustment is an assumption, not a payment. Each spread is the full bid–ask width divided by its midpoint, multiplied by 10,000. Adding spreads on top of crossing quotes is an extra conservative allowance. The fee and slippage assumptions are illustrative, not live quotes. The premium must **exceed** the cost; a tie does not qualify. See [expected output](threshold.txt).

## Verify and adapt

```sh
python3 -B -m unittest -v
sha256sum -c SHA256SUMS
```

The tests cover accounting before settlement, the failed deposit, units, the exact entry boundary and both reference outputs. The hashes identify the distributed files. The examples demonstrate bookkeeping, not a historical backtest, verified fills, or a trading recommendation.

Original Python code: [Apache 2.0](LICENSE). Original explanations and example outputs: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). See [NOTICE](NOTICE) for context and [publication scope](PUBLICATION_RIGHTS_REVIEW.md) for what’s excluded.
