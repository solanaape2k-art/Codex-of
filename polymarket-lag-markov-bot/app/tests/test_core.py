import asyncio

from app.features.engine import FeatureEngine
from app.markov.model import MarkovModel, State
from app.paper_execution.simulator import PaperExecutor
from app.risk.engine import RiskEngine, RiskInput
from app.storage.models import Tick
from app.storage.sqlite_store import SQLiteStore
from app.strategy.signals import compute_signals


def test_state_classification_and_transition_matrix() -> None:
    m = MarkovModel()
    s = m.classify({"realized_vol": 0.0, "lag_score": 0.004, "ret_5s": 0.0})
    assert s == State.POLY_LAG_UP
    m.update(s)
    p = m.probs(State.FLAT)
    assert p[State.POLY_LAG_UP.value] == 1.0


def test_edge_calculation() -> None:
    signals = compute_signals(fair_prob=0.62, yes_ask=0.55, no_ask=0.5, min_edge=0.04)
    assert any(s.action == "BUY_YES" for s in signals)


def test_risk_rejection() -> None:
    r = RiskEngine(0.03, 100, 0.04, 45, 240, 500)
    ok, reason = r.validate(RiskInput(0.04, 200, 0.10, 100, 10000, 0, 50, 0, 0))
    assert not ok and "spread" in reason


def test_paper_fill_simulation() -> None:
    ex = PaperExecutor()
    fill = ex.simulate_buy(ask=0.52, req_qty=100, depth_qty=30)
    assert fill.filled_qty == 30 and fill.missed_qty == 70


def test_database_writes(tmp_path) -> None:
    db = SQLiteStore(str(tmp_path / "t.db"))

    async def run() -> None:
        await db.init()
        await db.write_tick(Tick(1.0, "binance", "BTCUSDT", 100.0, 1.0, "test"))

    asyncio.run(run())


def test_feature_engine() -> None:
    f = FeatureEngine()
    out = f.update(100.0, 100000.0, 0.50, 0.02, 1000)
    assert "lag_score" in out
