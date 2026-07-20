import unittest
import json
from unittest.mock import patch, MagicMock

from bitcoin_price import get_bitcoin_verdict, EXPENSIVE, CHEAP


class BitcoinPriceTest(unittest.TestCase):

    @patch("bitcoin_price.requests")
    def test_expensive(self, requests_mock):
        response_mock = MagicMock()
        response_mock.status_code = 200
        response_mock.json.return_value = {"bitcoin": {"usd": 100_000}}

        requests_mock.get.return_value = response_mock

        self.assertEqual(EXPENSIVE, get_bitcoin_verdict("usd"))

    @patch("bitcoin_price.requests")
    def test_cheap(self, requests_mock):
        response_mock = MagicMock()
        response_mock.status_code = 200
        response_mock.json.return_value = {"bitcoin": {"usd": 40_000}}

        requests_mock.get.return_value = response_mock

        self.assertEqual(CHEAP, get_bitcoin_verdict("usd"))

    @patch("bitcoin_price.requests")
    def test_error_from_server(self, requests_mock):
        response_mock = MagicMock()
        response_mock.status_code = 404
        response_mock.json.return_value = {"error": "Too many requests"}

        requests_mock.get.return_value = response_mock

        with self.assertRaises(RuntimeError):
            get_bitcoin_verdict("usd")

    @patch("bitcoin_price.requests")
    def test_with_real_response(self, requests_mock):
        with open("coingecko_example_response.json") as f:
            body = json.load(f)

        response_mock = MagicMock()
        response_mock.status_code = 200
        response_mock.json.return_value = body

        requests_mock.get.return_value = response_mock

        self.assertEqual(EXPENSIVE, get_bitcoin_verdict("usd"))

    @patch("bitcoin_price.requests")
    def test_calls_correct_url(self, requests_mock):
        response_mock = MagicMock()
        response_mock.status_code = 200
        response_mock.json.return_value = {"bitcoin": {"usd": 100_000}}

        requests_mock.get.return_value = response_mock

        get_bitcoin_verdict("usd")

        requests_mock.get.assert_called_once_with(
            "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        )


if __name__ == "__main__":
    unittest.main()
