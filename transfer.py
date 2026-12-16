"""Synthetic example only. Match both legs, ignoring fees and price changes during transfers."""
from fractions import Fraction as F

units = F(1)
entry = 100
margin = 100
for price in (160, 210):
    pnl = units * (entry - price)
    before = margin + pnl
    sale = units * price / 4
    margin += pnl / 4
    units *= F(3, 4)
    after_cut = margin + units * (entry - price)
    assert after_cut == before
    margin += sale
    after = margin + units * (entry - price)
    assert after == before + sale
    print(f"BTC {price} | units {float(units):.4f} | short equity before {float(before):.2f}"
          f" | after deposit {float(after):.2f}")
