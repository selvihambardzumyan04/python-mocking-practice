import requests

EXPENSIVE = "EXPENSIVE"
CHEAP = "CHEAP"

THRESHOLD = 50_000


def get_bitcoin_verdict(currency: str) -> str:
    """
    Checks the current Bitcoin price in the given currency (e.g. 'usd', 'eur')
    and says whether it is EXPENSIVE or CHEAP.

    Reference: https://docs.coingecko.com/reference/simple-price
    """
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies={currency}".format(
        currency=currency,
    )
    response = requests.get(url)

    if response.status_code != 200:
        msg = "coingecko.com returned non-200 code. Actual code is: {code}, message is: {message}".format(
            code=str(response.status_code),
            message=response.json()["error"],
        )
        raise RuntimeError(msg)

    price = response.json()["bitcoin"][currency]

    if price > THRESHOLD:
        return EXPENSIVE
    else:
        return CHEAP
