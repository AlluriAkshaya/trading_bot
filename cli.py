import argparse
import logging

from bot.client import get_client
from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity
)
from bot.logging_config import setup_logging


def print_summary(symbol, side, order_type, quantity, price):

    print("\nOrder Request Summary")
    print("----------------------")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Order Type: {order_type}")
    print(f"Quantity: {quantity}")

    if price:
        print(f"Price: {price}")


def print_response(order):

    print("\nOrder Response")
    print("----------------------")
    print(f"Order ID: {order.get('orderId')}")
    print(f"Status: {order.get('status')}")
    print(f"Executed Qty: {order.get('executedQty')}")
    print(f"Avg Price: {order.get('avgPrice')}")


def main():

    setup_logging()

    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:

        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = args.price

        print_summary(symbol, side, order_type, quantity, price)

        client = get_client()

        if order_type == "MARKET":

            order = place_market_order(
                client,
                symbol,
                side,
                quantity
            )

        elif order_type == "LIMIT":

            if not price:
                raise ValueError("LIMIT order requires --price")

            order = place_limit_order(
                client,
                symbol,
                side,
                quantity,
                price
            )

        print_response(order)

        print("\nSUCCESS: Order placed!")

    except Exception as e:

        logging.error(str(e))
        print("\nFAILED:", str(e))


if __name__ == "__main__":
    main()