from bot.logging_config import setup_logger

logger = setup_logger()

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logger.info(
            f"Placing order: {symbol} {side} {order_type} qty={quantity} price={price}"
        )

        if order_type == "MARKET":
            response = client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )
        else:
            response = client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(f"Order response: {response}")
        return response

    except Exception as e:
        logger.exception("Order placement failed")
        raise e
