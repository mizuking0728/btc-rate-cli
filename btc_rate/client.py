from __future__ import annotations

import json
from decimal import Decimal
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


API_URL = "https://api.coingecko.com/api/v3/simple/price"


class BitcoinRateError(RuntimeError):
    """Raised when the Bitcoin rate cannot be fetched or parsed."""


def get_bitcoin_rate(currency: str = "usd") -> Decimal:
    """Fetch the latest Bitcoin price for a fiat currency."""
    normalized_currency = currency.strip().lower()
    if not normalized_currency:
        raise BitcoinRateError("Currency must not be empty.")

    params = urlencode({"ids": "bitcoin", "vs_currencies": normalized_currency})
    url = f"{API_URL}?{params}"
    request = Request(url, headers={"User-Agent": "btc-rate-cli/0.1.0"})

    try:
        with urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        raise BitcoinRateError(f"API request failed with HTTP {exc.code}.") from exc
    except URLError as exc:
        raise BitcoinRateError(f"Could not connect to the API: {exc.reason}") from exc
    except json.JSONDecodeError as exc:
        raise BitcoinRateError("API returned invalid JSON.") from exc

    try:
        raw_rate = payload["bitcoin"][normalized_currency]
    except KeyError as exc:
        raise BitcoinRateError(f"Currency '{normalized_currency}' was not found in the API response.") from exc

    return Decimal(str(raw_rate))
