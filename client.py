from binance.client import Client
from bot.config import API_KEY, API_SECRET

client = Client(
    API_KEY,
    API_SECRET,
    testnet=True
)

# Binance Futures Testnet URL
client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

print("Connected to Binance Futures Testnet Successfully!")