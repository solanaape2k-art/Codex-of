from __future__ import annotations

from collections import Counter, defaultdict
from enum import StrEnum


class State(StrEnum):
    FLAT = "FLAT"
    BTC_UP = "BTC_UP"
    BTC_DOWN = "BTC_DOWN"
    VOL_SPIKE = "VOL_SPIKE"
    POLY_LAG_UP = "POLY_LAG_UP"
    POLY_LAG_DOWN = "POLY_LAG_DOWN"
    REVERSAL_RISK = "REVERSAL_RISK"


class MarkovModel:
    def __init__(self) -> None:
        self.transitions: dict[State, Counter[State]] = defaultdict(Counter)
        self.current_state = State.FLAT

    def classify(self, f: dict[str, float]) -> State:
        if f["realized_vol"] > 0.01:
            return State.VOL_SPIKE
        if f["lag_score"] > 0.003:
            return State.POLY_LAG_UP
        if f["lag_score"] < -0.003:
            return State.POLY_LAG_DOWN
        if f["ret_5s"] > 0.001:
            return State.BTC_UP
        if f["ret_5s"] < -0.001:
            return State.BTC_DOWN
        return State.FLAT

    def update(self, nxt: State) -> None:
        self.transitions[self.current_state][nxt] += 1
        self.current_state = nxt

    def probs(self, state: State | None = None) -> dict[str, float]:
        s = state or self.current_state
        c = self.transitions[s]
        total = sum(c.values()) or 1
        return {k.value: v / total for k, v in c.items()}
