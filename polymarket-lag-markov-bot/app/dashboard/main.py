from fastapi import FastAPI

app = FastAPI(title="Polymarket Lag Markov Bot Dashboard")

state = {
    "btc_price": None,
    "yes_price": None,
    "no_price": None,
    "markov_state": "FLAT",
    "transition_probabilities": {},
    "edge": 0.0,
    "rejected_trades": [],
    "paper_pnl": 0.0,
    "open_positions": [],
}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/state")
def get_state() -> dict:
    return state
