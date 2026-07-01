# Binance Futures Trading Bot

A Python-based trading bot that places Market and Limit orders on the Binance Futures Testnet using the Binance API.

## Features

- Place Market Orders
- Place Limit Orders
- Supports BUY and SELL orders
- Binance Futures Testnet Integration
- Environment Variable Support (.env)
- Logging for API requests and responses
- Input Validation
- Error Handling
- Modular Project Structure

## Project Structure

```
Trading_Bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── config.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading_bot.log
│
├── cli.py
├── market_order_test.py
├── limit_order_test.py
├── balance_test.py
├── client_test.py
├── README.md
├── requirements.txt
└── .env
```

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Trading_Bot.git
```

Go to project directory

```bash
cd Trading_Bot
```

Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file.

```env
API_KEY=YOUR_API_KEY
API_SECRET=YOUR_API_SECRET
```

## Running the Project

### Check Connection

```bash
python client_test.py
```

### Place Market Order

```bash
python market_order_test.py
```

### Place Limit Order

```bash
python limit_order_test.py
```

## Logging

Logs are automatically stored inside:

```
logs/trading_bot.log
```

## Technologies Used

- Python 3
- python-binance
- python-dotenv
- Binance Futures Testnet

## Author

Sakshat Salekar