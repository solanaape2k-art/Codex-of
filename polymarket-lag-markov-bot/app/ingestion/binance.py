from __future__ import annotations

import json
import time
from typing import Any

from app.storage.models import Tick


def normalize_binance_trade(raw: str) -> Tick:
    data: dict[str, Any] = json.loads(raw)
    return Tick(
        timestamp=float(data.get("T", int(time.time() * 1000))) / 1000,
        exchange="binance",
        symbol=str(data.get("s", "BTCUSDT")),
        price=float(data["p"]),
        size=float(data["q"]),
        source="websocket",
    )
