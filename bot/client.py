import os
from binance.client import Client
from dotenv import load_dotenv

TESTNET_URL = "https://testnet.binancefuture.com"


def get_client():
    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise RuntimeError("BINANCE_API_KEY or BINANCE_API_SECRET not found")

    client = Client(api_key, api_secret)

    # USDT-M Futures Testnet
    client.FUTURES_URL = TESTNET_URL
    client.FUTURES_DATA_URL = TESTNET_URL

    return client
