import argparse

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.orders import place_market_order, place_limit_order


def print_request_summary(args):
    print("\nOrder Request Summary")
    print("---------------------")
    print("Symbol   :", args.symbol)
    print("Side     :", args.side)
    print("Type     :", args.type)
    print("Quantity :", args.quantity)
    print("Price    :", args.price)


def print_order_response(resp):
    print("\nOrder Response")
    print("---------------------")
    print("orderId     :", resp.get("orderId"))
    print("status      :", resp.get("status"))
    print("executedQty :", resp.get("executedQty"))

    avg_price = resp.get("avgPrice")
    if not avg_price or float(avg_price) == 0:
        avg_price = resp.get("price")

    print("avgPrice    :", avg_price)


def main():

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        args.side = args.side.upper()
        args.type = args.type.upper()

        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.type)

        print_request_summary(args)

        if args.type == "MARKET":
            response = place_market_order(
                args.symbol,
                args.side,
                args.quantity
            )
        else:
            response = place_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )

        print_order_response(response)

        print("\nOrder placed successfully")

    except Exception as e:
        print("\nOrder failed")
        print("Reason:", str(e))


if __name__ == "__main__":
    main()
