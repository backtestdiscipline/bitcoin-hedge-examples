"""Simple fixed-notional arithmetic. Inputs are illustrative, not market observations."""

from argparse import ArgumentParser
from decimal import Decimal as D


def totals(carry_pct, cycles, fee_bp, share_pct):
    """Carry after borrowing, before dealing, is a percent of a fixed short size."""
    if cycles < 1 or fee_bp < 0 or not 0 < share_pct <= 100:
        raise ValueError('Need positive cycles, nonnegative fees and a share in (0, 100]')
    fees_pct = cycles * fee_bp / 100
    net_pct = carry_pct - fees_pct
    return carry_pct * 100 / cycles, fees_pct, net_pct, net_pct * share_pct / 100


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--carry-pct', type=D, default=D('1.2'), help='total carry on the short, not per cycle')
    parser.add_argument('--cycles', type=int, default=10, help='completed round trips')
    parser.add_argument('--fee-bp', type=D, default=D(15), help='total per round trip in basis points')
    parser.add_argument('--share-pct', type=D, default=D(50), help='short size as percent of starting capital')
    avg, fees, short, capital = totals(**vars(parser.parse_args()))
    print(f'Mean carry per round trip: {avg:.3f} bp')
    print(f'Total fees / short size: {fees:.3f}%')
    print(f'Net carry / short size: {short:+.3f}%')
    print(f'Net carry / starting capital: {capital:+.3f}%')
