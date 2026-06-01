# Binance Futures Testnet Trading Bot

A Python-based CLI Trading Bot for Binance Futures Testnet (USDT-M) that supports Market and Limit orders, BUY/SELL operations, input validation, logging, and exception handling.

---

## Features

- Place **Market Orders**
- Place **Limit Orders**
- Support for **BUY** and **SELL** orders
- Command Line Interface (CLI) using `argparse`
- Input validation
- Structured project architecture
- Logging of requests, responses, and errors
- Exception handling for API and network errors
- Binance Futures Testnet integration

---

## Project Structure

```text
trading-bot/
│
├── main.py
├── config.py
├── logger.py
├── .env
├── requirements.txt
│
├── client/
│   └── binance_client.py
│
├── utils/
│   └── validators.py
│
└── logs/
    └── trading_bot.log
```

---

## Prerequisites

- Python 3.8+
- Binance Futures Testnet Account
- Binance Testnet API Key and Secret

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd trading-bot
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root directory.

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
BASE_URL=https://testnet.binancefuture.com
```

---

## Binance Futures Testnet

Base URL:

```text
https://testnet.binancefuture.com
```

---

## Usage

### Market Buy Order

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Market Sell Order

```bash
python main.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### Limit Buy Order

```bash
python main.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 70000
```

### Limit Sell Order

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 80000
```

---

## Example Output

```text
===== ORDER REQUEST =====

Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001

===== ORDER RESPONSE =====

Order ID      : 123456789
Status        : FILLED
Executed Qty  : 0.001
Avg Price     : 72664.30

✅ Order placed successfully
```

---

## Logging

All API requests, responses, and errors are stored in:

```text
logs/trading_bot.log
```

Example:

```text
2025-06-01 16:00:00 - INFO - MARKET ORDER: BTCUSDT BUY 0.001
2025-06-01 16:00:02 - INFO - Order placed successfully
```

---

## Error Handling

The application handles:

- Invalid order side
- Invalid order type
- Invalid quantity
- Missing limit price
- Binance API exceptions
- Network failures
- Unexpected runtime exceptions

---

## Dependencies

```txt
python-binance
python-dotenv
```

Install manually:

```bash
pip install python-binance python-dotenv
```

---

## Future Improvements

- Stop-Loss Orders
- Take-Profit Orders
- Position Monitoring
- Real-Time Price Tracking
- Docker Support
- Unit Testing with Pytest
- Rich CLI Interface
- Configuration Profiles (Testnet/Mainnet)

---

## Author

**Gaurav Joshi**

B.Tech CSE (AI & ML)

---

## Disclaimer

This project is intended for educational and testing purposes only. It uses Binance Futures Testnet and does not place real-money trades.
