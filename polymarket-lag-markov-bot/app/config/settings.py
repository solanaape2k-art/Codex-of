from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    sqlite_path: str = Field(default="app.db")
    bankroll_usd: float = Field(default=10_000)
    daily_loss_limit_usd: float = Field(default=500)

    min_edge: float = Field(default=0.04)
    max_spread: float = Field(default=0.03)
    min_time_left_seconds: int = Field(default=45)
    max_time_left_seconds: int = Field(default=240)
    min_depth_usd: float = Field(default=100)

    binance_ws_url: str = Field(default="wss://stream.binance.com:9443/ws/btcusdt@trade")
    polymarket_ws_url: str = Field(default="wss://clob.polymarket.com/ws")
    poly_yes_token_id: str = Field(default="YES_TOKEN_ID")
    poly_no_token_id: str = Field(default="NO_TOKEN_ID")
