import argparse

from client.binance_client import (
    BinanceFuturesClient
)

from utils.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)

from logger import logger


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--symbol",
        required=True
    )

    parser.add_argument(
        "--side",
        required=True
    )

    parser.add_argument(
        "--type",
        required=True
    )

    parser.add_argument(
        "--quantity",
        required=True
    )

    parser.add_argument(
        "--price"
    )

    args = parser.parse_args()

    try:

        symbol = args.symbol.upper()

        side = validate_side(
            args.side
        )

        order_type = validate_order_type(
            args.type
        )

        quantity = validate_quantity(
            args.quantity
        )

        print("\n===== ORDER REQUEST =====")

        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity}")

        client = (
            BinanceFuturesClient()
        )

        if order_type == "MARKET":

            order = (
                client.place_market_order(
                    symbol,
                    side,
                    quantity
                )
            )

        else:

            price = validate_price(
                args.price
            )

            print(f"Price    : {price}")

            order = (
                client.place_limit_order(
                    symbol,
                    side,
                    quantity,
                    price
                )
            )

        order_info = (
            client.get_order_details(
                symbol,
                order["orderId"]
            )
        )

        print(
            "\n===== ORDER RESPONSE ====="
        )

        print(
            f"Order ID      : "
            f"{order_info['orderId']}"
        )

        print(
            f"Status        : "
            f"{order_info['status']}"
        )

        print(
            f"Executed Qty  : "
            f"{order_info['executedQty']}"
        )

        print(
            f"Avg Price     : "
            f"{order_info.get('avgPrice')}"
        )

        print(
            "\n✅ Order placed successfully"
        )

    except Exception as e:

        logger.error(str(e))

        print(
            f"\n❌ Order Failed: {e}"
        )


if __name__ == "__main__":
    main()