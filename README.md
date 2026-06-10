# Codex-of

A static research dashboard for a Polymarket/BTC 5-minute trading bot concept. It scans 10,000 parameterized strategy variants, ranks the best 50 on a $100 bankroll, and renders an image-inspired dark trading console.

## What was scanned

The strategy universe is derived from public GitHub/backtesting examples and technical-rule research:

- Bollinger Bands mean reversion: https://github.com/coasensi/bollingerbands-backtest
- RSI, Bollinger Bands, and MACD backtesting patterns: https://github.com/slowpoke111/pyBacktest
- MA crossover, RSI, MACD, Bollinger, momentum, and stochastic backtester families: https://lldaryall.github.io/Quantitative-Trading-Strategy-Backtester/
- Cryptocurrency moving-average technical-rule research: https://www.sciencedirect.com/science/article/pii/S1544612319308852
- Bitcoin technical-rule evidence: https://www.sciencedirect.com/science/article/pii/S1059056024003010

## Run locally

```bash
npm run backtest
npm run check
python3 -m http.server 4173
```

Then open `http://localhost:4173`.

## Important risk notice

Backtests are research only. The generated rankings are not financial advice and do not guarantee live profitability. Real fills can be affected by slippage, fees, liquidity, latency, exchange rules, Polymarket constraints, outages, and data-snooping bias.
