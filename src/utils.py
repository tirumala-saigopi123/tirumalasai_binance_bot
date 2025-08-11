import logging
from binance.client import Client
from binance.enums import *

# Configure logging
logging.basicConfig(filename="bot.log",
                    level=logging.INFO,
                    format="%(asctime)s [%(levelname)s] %(message)s")

class BinanceConnector:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)
        if testnet:
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
        logging.info("Connected to Binance Futures (Testnet=%s)", testnet)

    def validate_symbol(self, symbol):
        exchange_info = self.client.futures_exchange_info()
        valid_symbols = [s["symbol"] for s in exchange_info["symbols"]]
        if symbol not in valid_symbols:
            logging.error("Invalid symbol: %s", symbol)
            raise ValueError(f"Symbol {symbol} not valid for Futures.")
        return True
