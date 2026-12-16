"""One invented coin, one isolated short, no fees or interest. All money in dollars."""

from argparse import ArgumentParser
from decimal import Decimal as D
from typing import NamedTuple


class Mark(NamedTuple):
    step: str
    price: D
    spot: D
    pending: D
    short_equity: D

    @property
    def combined(self):
        return self.spot + self.pending + self.short_equity


def ledger(last_price):
    """Sell and reduce at 160. Check the short BEFORE settling the proceeds."""
    price = D(last_price)
    if not price.is_finite() or price <= 0:
        raise ValueError('Use a positive, finite price')
    entry = margin = D(100)
    spot = short = D(1)
    pending = D(0)

    def mark(step, quote):
        equity = margin + short * (entry - quote)
        return Mark(step, quote, spot * quote, pending, equity)

    yield mark('Start', entry)
    sale = D(160)
    yield mark('Rally', sale)
    cut = D('0.25')
    spot -= cut
    pending = cut * sale
    yield mark('Sell spot', sale)
    # Realize the loss on the closed slice. Do not book the proceeds yet.
    margin += cut * (entry - sale)
    short -= cut
    yield mark('Reduce short', sale)
    check = mark('Before deposit', price)
    yield check
    if check.short_equity <= 0:
        return  # No liquidation fill or recovery value assumed.
    margin += pending
    pending = D(0)
    yield mark('After deposit', price)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('price', nargs='?', default='160', help='price before deposit')
    args = parser.parse_args()
    print(f'{"Step":16} {"Price":>8} {"Spot":>9} {"Pending":>9} {"Short equity":>13} {"Combined":>10}')
    for row in ledger(args.price):
        print(f'{row.step:16} {row.price:8.2f} {row.spot:9.2f} {row.pending:9.2f} '
              f'{row.short_equity:13.2f} {row.combined:10.2f}')
        if row.short_equity <= 0:
            print('Stop: short equity exhausted before deposit. Combined is a mark, not a payout.')
