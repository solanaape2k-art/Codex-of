from dataclasses import dataclass


@dataclass(slots=True)
class Signal:
    action: str
    edge: float


def compute_signals(fair_prob: float, yes_ask: float, no_ask: float, min_edge: float) -> list[Signal]:
    out: list[Signal] = []
    if fair_prob - yes_ask >= min_edge:
        out.append(Signal("BUY_YES", fair_prob - yes_ask))
    if (1 - fair_prob) - no_ask >= min_edge:
        out.append(Signal("BUY_NO", (1 - fair_prob) - no_ask))
    return out
