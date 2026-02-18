def validate_side(side):
    if side not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")


def validate_order_type(order_type):
    if order_type not in ("MARKET", "LIMIT"):
        raise ValueError("order type must be MARKET or LIMIT")


def validate_quantity(quantity):
    if quantity is None or quantity <= 0:
        raise ValueError("quantity must be greater than 0")


def validate_price(price, order_type):
    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("price must be provided and greater than 0 for LIMIT order")
