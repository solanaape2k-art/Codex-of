from dataclasses import dataclass


@dataclass(slots=True)
class Tick:
    timestamp: float
    exchange: str
    symbol: str
    price: float
    size: float
    source: str
