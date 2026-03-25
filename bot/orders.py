import time

def place_market_order(client, symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        # wait briefly and fetch updated status
        time.sleep(1)

        updated_order = client.futures_get_order(
            symbol=symbol,
            orderId=order['orderId']
        )

        return updated_order

    except Exception as e:
        raise Exception(f"Error placing market order: {e}")
    
def place_limit_order(client, symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        return order
    except Exception as e:
        raise Exception(f"Error placing limit order: {e}")