from decimal import Decimal
from unittest import TestCase
from unittest.mock import patch

from btc_rate.client import get_bitcoin_rate


class GetBitcoinRateTest(TestCase):
    def test_get_bitcoin_rate_uses_requested_currency(self):
        captured = {}

        def fake_urlopen(request, timeout):
            captured["url"] = request.full_url
            captured["timeout"] = timeout
            return FakeResponse()

        with patch("btc_rate.client.urlopen", fake_urlopen):
            self.assertEqual(get_bitcoin_rate("jpy"), Decimal("12345.67"))

        self.assertIn("vs_currencies=jpy", captured["url"])
        self.assertEqual(captured["timeout"], 10)


class FakeResponse:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
            return None

    def read(self):
        return b'{"bitcoin":{"jpy":12345.67}}'
