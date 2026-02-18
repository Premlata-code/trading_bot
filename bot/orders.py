from binance.exceptions import BinanceAPIException
from .client import get_client
from .logging_config import get_logger


def place_market_order(symbol, side, quantity):

    logger = get_logger("market_order", "market_order.log")
    client = get_client()

    try:
        logger.info(
            f"Request -> symbol={symbol}, side={side}, type=MARKET, quantity={quantity}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"Response -> {response}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error -> {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error -> {e}")
        raise


def place_limit_order(symbol, side, quantity, price):

    logger = get_logger("limit_order", "limit_order.log")
    client = get_client()

    try:
        logger.info(
            f"Request -> symbol={symbol}, side={side}, type=LIMIT, quantity={quantity}, price={price}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(f"Response -> {response}")

        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error -> {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error -> {e}")
        raise
