from __future__ import annotations

import argparse
import sys

from .client import BitcoinRateError, get_bitcoin_rate


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="btc-rate",
        description="Fetch the latest Bitcoin price.",
    )
    parser.add_argument(
        "--currency",
        "-c",
        default="usd",
        help="Fiat currency code such as usd, jpy, or eur. Default: usd",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    currency = args.currency.lower()

    try:
        rate = get_bitcoin_rate(currency)
    except BitcoinRateError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"BTC/{currency.upper()}: {rate}")
    print("Source: CoinGecko")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
