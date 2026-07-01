from bot.orders import place_market_order

order = place_market_order(
    symbol="BTCUSDT",
    side="BUY",
    quantity=0.001
)

print(order)