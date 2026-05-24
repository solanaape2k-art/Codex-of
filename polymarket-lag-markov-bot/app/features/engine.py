from __future__ import annotations

import math
from collections import deque


class FeatureEngine:
    def __init__(self, maxlen: int = 120) -> None:
        self.btc = deque(maxlen=maxlen)
        self.poly_mid = deque(maxlen=maxlen)

    def update(self, ts: float, btc_price: float, poly_mid: float, spread: float, depth: float) -> dict[str, float]:
        self.btc.append((ts, btc_price))
        self.poly_mid.append((ts, poly_mid))

        def ret(window: int) -> float:
            older = [x for x in self.btc if ts - x[0] >= window]
            if not older:
                return 0.0
            return (btc_price / older[-1][1]) - 1

        returns = [ret(1), ret(5), ret(15), ret(60)]
        rv = math.sqrt(sum(r * r for r in returns) / max(1, len(returns)))
        poly_chg = 0.0 if len(self.poly_mid) < 2 else poly_mid - self.poly_mid[-2][1]
        lag_score = returns[1] - poly_chg
        imbalance = (depth - spread) / max(depth, 1e-9)
        return {
            "ret_1s": returns[0], "ret_5s": returns[1], "ret_15s": returns[2], "ret_60s": returns[3],
            "realized_vol": rv, "poly_mid_change": poly_chg, "spread": spread, "depth": depth,
            "imbalance": imbalance, "lag_score": lag_score,
        }
