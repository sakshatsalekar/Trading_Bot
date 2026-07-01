from bot.client import client

ticker = client.get_symbol_ticker(symbol="BTCUSDT")

print("BTCUSDT Price:", ticker["price"])