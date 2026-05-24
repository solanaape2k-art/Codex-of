from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class PolyBook:
    timestamp: float
    yes_bid: float
    yes_ask: float
    no_bid: float
    no_ask: float
    midpoint: float
    spread: float
    depth_usd: float



def normalize_polymarket_book(evt: dict[str, Any]) -> PolyBook:
    yes_bid = float(evt.get("yes_bid", 0.0))
    yes_ask = float(evt.get("yes_ask", 1.0))
    no_bid = float(evt.get("no_bid", 0.0))
    no_ask = float(evt.get("no_ask", 1.0))
    midpoint = (yes_bid + yes_ask) / 2
    spread = max(0.0, yes_ask - yes_bid)
    depth_usd = float(evt.get("depth_usd", 0.0))
    return PolyBook(
        timestamp=float(evt["timestamp"]),
        yes_bid=yes_bid,
        yes_ask=yes_ask,
        no_bid=no_bid,
        no_ask=no_ask,
        midpoint=midpoint,
        spread=spread,
        depth_usd=depth_usd,
    )
