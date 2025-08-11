from binance.enums import *
from utils import BinanceConnector, logging

def place_limit_order(connector, symbol, side, quantity, price):
    try:
        connector.validate_symbol(symbol)
        order = connector.client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_LIMIT,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=quantity,
            price=price
        )
        logging.info("Limit Order placed: %s", order)
        return order
    except Exception as e:
        logging.error("Error placing limit order: %s", e)
        raise
