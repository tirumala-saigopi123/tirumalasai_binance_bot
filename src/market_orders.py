from binance.enums import *
from utils import BinanceConnector, logging

def place_market_order(connector, symbol, side, quantity):
    try:
        connector.validate_symbol(symbol)
        order = connector.client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )
        logging.info("Market Order placed: %s", order)
        return order
    except Exception as e:
        logging.error("Error placing market order: %s", e)
        raise
