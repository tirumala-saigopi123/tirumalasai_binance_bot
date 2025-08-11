from binance.enums import *
from utils import BinanceConnector, logging

def place_stop_limit_order(connector, symbol, side, quantity, price, stop_price):
    try:
        connector.validate_symbol(symbol)
        order = connector.client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_STOP,
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce=TIME_IN_FORCE_GTC
        )
        logging.info("Stop-Limit Order placed: %s", order)
        return order
    except Exception as e:
        logging.error("Error placing stop-limit order: %s", e)
        raise
