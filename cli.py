import argparse
from bot.validators import validate_order
from bot.client import BinanceClient
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import setup_logger
import logging

API_KEY = "API KEY "
API_SECRET = "SECRET KEY"


def parse_args():
    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

    return parser.parse_args()


def main():
    setup_logger()
    args = parse_args()

    # Validation
    try:
        validate_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )
    except ValueError as e:
        print(f"Validation Error: {e}")
        return

    client = BinanceClient(API_KEY, API_SECRET).get_client()
    logging.info(f"Placing {args.side} {args.type} order for {args.symbol}, Qty: {args.quantity}, Price: {args.price}")
    try:
        if args.type == "MARKET":
            order = place_market_order(
                client,
                args.symbol,
                args.side,
                args.quantity
            )

        elif args.type == "LIMIT":
            order = place_limit_order(
                client,
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )

        else:
            print("Invalid order type")
            return

        print("Order Successful!")
        print(f"Order ID: {order['orderId']}")
        print(f"Status: {order['status']}")
        print(f"Executed Qty: {order['executedQty']}")
        logging.info(f"Order Success: {order}")

    except Exception as e:
        print(str(e))
        logging.error(str(e))


if __name__ == "__main__":
    main()