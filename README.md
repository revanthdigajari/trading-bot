# Trading Bot - Binance Futures Testnet

## 📌 Overview
This project is a Python-based CLI trading bot that interacts with Binance Futures Testnet (USDT-M). It allows users to place MARKET and LIMIT orders with proper validation, logging, and error handling.

---

## 🚀 Features
- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL
- CLI-based input
- Input validation
- Logging of requests and responses
- Error handling

---

## 🛠️ Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd trading_bot
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## 🔑 API Setup

- Create Binance Futures Testnet account  
- Generate API Key and Secret  
- Add them in `cli.py`

---

## ▶️ How to Run

### MARKET Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### LIMIT Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 70000
```

---

## 📄 Sample Output

```
Order Successful!
Order ID: 12991855193
Status: FILLED
Executed Qty: 0.002
```

---

## 📁 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── cli.py
├── README.md
└── requirements.txt
```

---

## 📝 Logs

Logs are stored in:
```
logs/app.log
```

Includes:
- Order requests
- Order responses
- Errors

---

## ⚠️ Assumptions
- Testnet environment is used
- Minimum order size follows Binance rules
- API keys are valid

---

## ✅ Status
✔ Fully functional and tested on Binance Futures Testnet
