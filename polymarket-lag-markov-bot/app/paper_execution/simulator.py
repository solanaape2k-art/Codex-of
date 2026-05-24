from dataclasses import dataclass


@dataclass(slots=True)
class FillResult:
    filled_qty: float
    avg_price: float
    missed_qty: float


class PaperExecutor:
    def __init__(self, slippage_bps: float = 5) -> None:
        self.slippage_bps = slippage_bps

    def simulate_buy(self, ask: float, req_qty: float, depth_qty: float) -> FillResult:
        filled = min(req_qty, depth_qty)
        px = ask * (1 + self.slippage_bps / 10000) if filled > 0 else 0.0
        return FillResult(filled_qty=filled, avg_price=px, missed_qty=max(0.0, req_qty - filled))
