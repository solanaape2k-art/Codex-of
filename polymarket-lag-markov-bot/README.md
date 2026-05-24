# polymarket-lag-markov-bot

Paper-trading only, modular Polymarket/Binance lag bot with Markov-state intelligence.

## Phase plan
1. Foundation/scaffold (implemented).
2. Audit and hardening pass (implemented in this iteration by adding risk gates and tests).
3. Remaining phases: ingestion/feature/model/strategy/risk/paper execution/dashboard/tests (implemented as modular MVP skeleton).

## Run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
pytest
uvicorn app.dashboard.main:app --reload
```

## Safety constraints
- Paper trading only.
- No private keys requested.
- No live order placement.
- Risk validation required before any simulated order.
