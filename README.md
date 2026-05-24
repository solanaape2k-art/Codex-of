# Codex-of

Polymarket trading bot on the 5min btc market taking every trade whichever contract side is valued higher within the last 36 seconds of a 5min market for btc on Polymarket.

## Markov bot

This repo now also includes a lightweight Markov-chain text bot for quick experiments.

### Run

```bash
python markov_bot.py --train sample_corpus.txt --prompt "bitcoin" --words 25 --seed 42
```

### Options

- `--train`: One or more text files used as training corpus.
- `--prompt`: Optional starting text.
- `--words`: Maximum number of tokens to generate.
- `--order`: Markov order (default `2`).
- `--seed`: Optional random seed for deterministic output.
