from binance.client import Client
from config import API_KEY, API_SECRET
from logger import logger
from time import sleep


class BinanceFuturesClient:

    def __init__(self):

        self.client = Client(
            API_KEY,
            API_SECRET
        )

        self.client.FUTURES_URL = (
            "https://testnet.binancefuture.com/fapi"
        )

    def place_market_order(
        self,
        symbol,
        side,
        quantity
    ):

        logger.info(
            f"MARKET ORDER: "
            f"{symbol} {side} {quantity}"
        )

        order = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(order)

        return order

    def place_limit_order(
        self,
        symbol,
        side,
        quantity,
        price
    ):

        logger.info(
            f"LIMIT ORDER: "
            f"{symbol} {side} "
            f"{quantity} @ {price}"
        )

        order = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(order)

        return order

    def get_order_details(
        self,
        symbol,
        order_id
    ):

        sleep(2)

        order_info = (
            self.client.futures_get_order(
                symbol=symbol,
                orderId=order_id
            )
        )

        return order_info