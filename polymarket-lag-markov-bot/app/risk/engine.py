from dataclasses import dataclass


@dataclass(slots=True)
class RiskInput:
    spread: float
    depth: float
    edge: float
    time_left: int
    bankroll: float
    open_exposure: float
    trade_size: float
    daily_pnl: float
    consecutive_losses: int


class RiskEngine:
    def __init__(self, max_spread: float, min_depth: float, min_edge: float, min_t: int, max_t: int, daily_loss_limit: float) -> None:
        self.max_spread = max_spread
        self.min_depth = min_depth
        self.min_edge = min_edge
        self.min_t = min_t
        self.max_t = max_t
        self.daily_loss_limit = daily_loss_limit

    def validate(self, x: RiskInput) -> tuple[bool, str]:
        if x.spread > self.max_spread:
            return False, "spread too wide"
        if x.depth < self.min_depth:
            return False, "liquidity too low"
        if x.edge < self.min_edge:
            return False, "edge too small"
        if not (self.min_t <= x.time_left <= self.max_t):
            return False, "time window invalid"
        if x.daily_pnl <= -self.daily_loss_limit:
            return False, "daily loss limit reached"
        if x.consecutive_losses >= 3:
            return False, "consecutive losses reached"
        if x.open_exposure > 0.05 * x.bankroll:
            return False, "open exposure exceeds bankroll limit"
        if x.trade_size > 0.01 * x.bankroll:
            return False, "single trade exceeds bankroll limit"
        return True, "ok"
