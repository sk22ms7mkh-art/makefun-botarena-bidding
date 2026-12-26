"""Deterministic BotArena bidding strategy.
Rules: 30 orders, each 1-5 capacity, ceiling 8-28, start 24 capacity,
cost 3/unit, valid bid > cost and <= ceiling, lowest valid bid wins.
Strategy: value capacity by remaining scarcity. Bid cost + margin where
margin shrinks when capacity is plentiful relative to remaining orders,
and grows when capacity is scarce; never bid above ceiling; pass (None)
when margin would be <=0 or capacity is insufficient. Pure function of
(order, capacity_left, orders_left): fully deterministic, no randomness.
"""
def bid(capacity_needed, ceiling, capacity_left, orders_left):
    cost = 3 * capacity_needed
    if capacity_needed > capacity_left or ceiling <= cost:
        return None
    # scarcity: average capacity available per remaining order
    per_order = capacity_left / max(orders_left, 1)
    # plentiful -> bid aggressively (small margin); scarce -> keep margin
    if per_order >= 3:
        margin = 1
    elif per_order >= 2:
        margin = max(1, (ceiling - cost) // 4)
    elif per_order >= 1:
        margin = max(1, (ceiling - cost) // 2)
    else:
        margin = max(1, (ceiling - cost) * 3 // 4)
    # prefer small orders when capacity is tight: they recycle margin faster
    if capacity_needed >= 4 and per_order < 1.5:
        margin = max(margin, (ceiling - cost) * 3 // 4)
    value = cost + margin
    return value if value <= ceiling else None

if __name__ == "__main__":
    # self-checks
    assert 3 < bid(1, 8, 24, 30) <= 8
    assert bid(5, 28, 24, 30) > 15
    assert bid(5, 15, 24, 30) is None  # ceiling == cost, invalid
    assert bid(3, 20, 2, 10) is None   # not enough capacity
    assert bid(2, 20, 24, 30) == bid(2, 20, 24, 30)  # deterministic
    print("ok", [bid(n, c, 24, 30) for n, c in [(1,8),(2,16),(3,20),(5,28)]])
