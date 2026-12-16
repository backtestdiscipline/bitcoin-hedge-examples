"""Reproduce the entry arithmetic using invented quotes only."""
def check(spot_bid,spot_ask,perp_bid,perp_ask):
    def spread(bid,ask):
        assert 0<bid<=ask
        return 20000*(ask-bid)/(ask+bid)
    round_trip_fees = 2*(7+4.5)
    slippage = 4*2
    cost = round_trip_fees + slippage + spread(spot_bid,spot_ask) + spread(perp_bid,perp_ask)
    deviation = 10000*(perp_bid-spot_ask)/perp_bid + 5
    return deviation, cost, deviation>cost

if __name__ == '__main__':
    for bid in [10020,10040]:
        dev,cost,enter=check(9999,10000,bid,bid+1)
        print(f"Deviation {dev:.2f} bp, cost threshold {cost:.2f} bp, enter {enter}")
