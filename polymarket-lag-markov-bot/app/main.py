"""Entrypoint skeleton for phased paper-trading bot."""

from app.config.logging import setup_logging


def main() -> None:
    setup_logging()
    print("Paper-trading bot scaffold ready. Run dashboard via uvicorn app.dashboard.main:app")


if __name__ == "__main__":
    main()
