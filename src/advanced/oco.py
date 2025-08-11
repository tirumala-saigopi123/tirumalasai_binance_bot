from binance.enums import *
from utils import BinanceConnector, logging

def place_oco_order(connector, symbol, side, quantity, take_profit_price, stop_price):
    try:
        connector.validate_symbol(symbol)
        tp_order = connector.client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_LIMIT,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=quantity,
            price=take_profit_price
        )
        sl_order = connector.client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_STOP_MARKET,
            stopPrice=stop_price,
            closePosition=True
        )
        logging.info("OCO Orders placed: TP=%s, SL=%s", tp_order, sl_order)
        return {"take_profit": tp_order, "stop_loss": sl_order}
    except Exception as e:
        logging.error("Error placing OCO order: %s", e)
        raise
