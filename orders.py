from binance.enums import *
from bot.client import client
from bot.logging_config import logger


def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_MARKET,
            quantity=quantity
        )

        logger.info(f"MARKET ORDER SUCCESS: {order}")
        print("Market Order Placed Successfully!")
        return order

    except Exception as e:
        logger.error(f"MARKET ORDER FAILED: {e}")
        print("Market Order Error:", e)
        return None


def place_limit_order(symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_LIMIT,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=quantity,
            price=price
        )

        logger.info(f"LIMIT ORDER SUCCESS: {order}")
        print("Limit Order Placed Successfully!")
        return order

    except Exception as e:
        logger.error(f"LIMIT ORDER FAILED: {e}")
        print("Limit Order Error:", e)
        return None