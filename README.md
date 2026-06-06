# btc-rate-cli

A tiny command-line tool that fetches the latest Bitcoin price.

`btc-rate-cli` is a small open-source project for developers who want a simple example of calling a public crypto price API from Python without external dependencies.

## Features

- Fetches the latest Bitcoin price
- Supports multiple fiat currencies
- Uses only the Python standard library
- Includes a reusable function and a CLI
- Friendly for beginners and small automation scripts

## Requirements

- Python 3.10 or later

## Installation

Clone this repository:

```bash
git clone https://github.com/YOUR_NAME/btc-rate-cli.git
cd btc-rate-cli
```

Run the CLI:

```bash
python -m btc_rate
```

## Usage

Get the Bitcoin price in USD:

```bash
python -m btc_rate
```

Get the price in JPY:

```bash
python -m btc_rate --currency jpy
```

Get the price in EUR:

```bash
python -m btc_rate --currency eur
```

Example output:

```text
BTC/USD: 105000.12
Source: CoinGecko
```

## Use As A Library

```python
from btc_rate import get_bitcoin_rate

rate = get_bitcoin_rate("usd")
print(rate)
```

## Testing

Run the test suite:

```bash
python -m unittest discover -s tests
```

## API Source

This project uses the public CoinGecko simple price endpoint:

```text
https://api.coingecko.com/api/v3/simple/price
```

## Roadmap

- Add more crypto assets
- Add JSON output
- Add caching for repeated requests
- Add GitHub Actions tests

## Contributing

Pull requests and issues are welcome. If you have an idea for a small improvement, please open an issue first so we can discuss it.

## License

MIT
