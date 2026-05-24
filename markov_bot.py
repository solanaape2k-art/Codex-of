"""Simple Markov-chain text bot.

Usage:
  python markov_bot.py --train corpus.txt --prompt "hello" --words 40
"""

from __future__ import annotations

import argparse
import random
import re
from collections import defaultdict
from typing import DefaultDict, Iterable, List, Sequence, Tuple

Token = str
State = Tuple[Token, ...]


class MarkovBot:
    def __init__(self, order: int = 2, seed: int | None = None) -> None:
        if order < 1:
            raise ValueError("order must be >= 1")
        self.order = order
        self.model: DefaultDict[State, List[Token]] = defaultdict(list)
        self.random = random.Random(seed)

    @staticmethod
    def tokenize(text: str) -> List[Token]:
        return re.findall(r"\w+|[^\w\s]", text.lower())

    def train(self, text: str) -> None:
        tokens = ["<s>"] * self.order + self.tokenize(text) + ["</s>"]
        for i in range(len(tokens) - self.order):
            state = tuple(tokens[i : i + self.order])
            nxt = tokens[i + self.order]
            self.model[state].append(nxt)

    def _next(self, state: State) -> Token:
        options = self.model.get(state)
        if not options:
            # Fallback to a random known state when prompt state is unseen.
            state = self.random.choice(list(self.model.keys()))
            options = self.model[state]
        return self.random.choice(options)

    def generate(self, prompt: str = "", words: int = 30) -> str:
        prompt_tokens = self.tokenize(prompt)
        state_tokens = (["<s>"] * self.order + prompt_tokens)[-self.order :]
        state: State = tuple(state_tokens)

        out: List[Token] = []
        for _ in range(words):
            token = self._next(state)
            if token == "</s>":
                break
            out.append(token)
            state = (*state[1:], token)

        return self._detokenize(out)

    @staticmethod
    def _detokenize(tokens: Sequence[Token]) -> str:
        text = ""
        for tok in tokens:
            if not text:
                text = tok
            elif re.match(r"[^\w\s]", tok):
                text += tok
            else:
                text += " " + tok
        return text


def read_text(paths: Iterable[str]) -> str:
    return "\n".join(open(p, "r", encoding="utf-8").read() for p in paths)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train and run a Markov text bot")
    parser.add_argument("--train", nargs="+", required=True, help="Training text file(s)")
    parser.add_argument("--prompt", default="", help="Optional prompt text")
    parser.add_argument("--words", type=int, default=30, help="Max words to generate")
    parser.add_argument("--order", type=int, default=2, help="Markov order")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    bot = MarkovBot(order=args.order, seed=args.seed)
    bot.train(read_text(args.train))
    print(bot.generate(prompt=args.prompt, words=args.words))


if __name__ == "__main__":
    main()
