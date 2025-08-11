import argparse
from utils import BinanceConnector
from market_orders import place_market_order
from limit_orders import place_limit_order
from advanced.stop_limit import place_stop_limit_order
from advanced.oco import place_oco_order
from binance.enums import SIDE_BUY, SIDE_SELL

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("order_type", choices=["market", "limit", "stop-limit", "oco"])
    parser.add_argument("symbol", help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("side", choices=["BUY", "SELL"])
    parser.add_argument("quantity", type=float)
    parser.add_argument("--price", type=float, help="Limit/Stop price")
    parser.add_argument("--stop_price", type=float, help="Stop trigger price")
    args = parser.parse_args()

    # Load API keys (replace with input prompt or env vars in real use)
    api_key = "YOUR_API_KEY"
    api_secret = "YOUR_API_SECRET"
    connector = BinanceConnector(api_key, api_secret)

    side_enum = SIDE_BUY if args.side == "BUY" else SIDE_SELL

    if args.order_type == "market":
        place_market_order(connector, args.symbol, side_enum, args.quantity)
    elif args.order_type == "limit":
        place_limit_order(connector, args.symbol, side_enum, args.quantity, args.price)
    elif args.order_type == "stop-limit":
        place_stop_limit_order(connector, args.symbol, side_enum, args.quantity, args.price, args.stop_price)
    elif args.order_type == "oco":
        place_oco_order(connector, args.symbol, side_enum, args.quantity, args.price, args.stop_price)

if __name__ == "__main__":
    main()
