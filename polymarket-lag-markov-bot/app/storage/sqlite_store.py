from __future__ import annotations

import sqlite3
from app.storage.models import Tick


SCHEMA = [
    """CREATE TABLE IF NOT EXISTS ticks (
    id INTEGER PRIMARY KEY, timestamp REAL, exchange TEXT, symbol TEXT,
    price REAL, size REAL, source TEXT)""",
    """CREATE TABLE IF NOT EXISTS orderbook_snapshots (
    id INTEGER PRIMARY KEY, timestamp REAL, market TEXT, yes_bid REAL, yes_ask REAL,
    no_bid REAL, no_ask REAL, midpoint REAL, spread REAL, depth_usd REAL)""",
    """CREATE TABLE IF NOT EXISTS trades (
    id INTEGER PRIMARY KEY, timestamp REAL, market TEXT, side TEXT, price REAL, size REAL)""",
    """CREATE TABLE IF NOT EXISTS features (
    id INTEGER PRIMARY KEY, timestamp REAL, payload TEXT)""",
    """CREATE TABLE IF NOT EXISTS signals (
    id INTEGER PRIMARY KEY, timestamp REAL, signal TEXT, edge REAL, state TEXT)""",
    """CREATE TABLE IF NOT EXISTS paper_orders (
    id INTEGER PRIMARY KEY, timestamp REAL, side TEXT, qty REAL, price REAL,
    status TEXT, reason TEXT)""",
    """CREATE TABLE IF NOT EXISTS paper_positions (
    id INTEGER PRIMARY KEY, timestamp REAL, side TEXT, qty REAL, avg_price REAL, market TEXT)""",
    """CREATE TABLE IF NOT EXISTS pnl (
    id INTEGER PRIMARY KEY, timestamp REAL, realized REAL, unrealized REAL, daily REAL)""",
]


class SQLiteStore:
    def __init__(self, path: str) -> None:
        self.path = path

    async def init(self) -> None:
        with sqlite3.connect(self.path) as db:
            for stmt in SCHEMA:
                db.execute(stmt)
            db.commit()

    async def write_tick(self, tick: Tick) -> None:
        with sqlite3.connect(self.path) as db:
            db.execute(
                "INSERT INTO ticks(timestamp,exchange,symbol,price,size,source) VALUES(?,?,?,?,?,?)",
                (tick.timestamp, tick.exchange, tick.symbol, tick.price, tick.size, tick.source),
            )
            db.commit()
