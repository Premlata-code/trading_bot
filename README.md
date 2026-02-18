# Binance Futures Testnet Trading Bot

## Description
A Python CLI application to place MARKET and LIMIT orders on Binance USDT-M
Futures Testnet.

## Setup
Create a Binance Futures Testnet account and generate API keys.

### 2. Create and activate virtual environment 

python3 -m venv venv
source venv/bin/activate

## Installation
pip3 install -r requirements.txt

## Environment Variables
Create a .env file in the project root:

BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret

## How to Run

MARKET order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

LIMIT order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000


---

## CLI Arguments

| Argument   | Description                                   |
|----------|-----------------------------------------------|
| --symbol | Trading symbol (example: BTCUSDT)             |
| --side   | BUY or SELL                                   |
| --type   | MARKET or LIMIT                               |
| --quantity | Order quantity                              |
| --price  | Required only when order type is LIMIT        |

---

## Console Output

The CLI prints:

- Order request summary
- Order response details:
  - orderId
  - status
  - executedQty
  - avgPrice (if available)
- Final success or failure message

---

## Logging

All API activity is written to log files inside the `logs/` directory.

The logs contain:

- request parameters
- API responses
- validation errors
- API errors
- network exceptions

Log files from:
- one MARKET order
- one LIMIT order

are included as part of the submission.

---

## Validation and Error Handling

The application handles:

- invalid symbol format
- invalid order side
- invalid order type
- missing price for LIMIT orders
- invalid quantity and price values
- Binance API errors
- network and connection failures

Clear error messages are shown in the terminal and also written to the log file.

---

## Design Overview

The project is structured into separate layers:

- `client.py`
  - Handles communication with the Binance Futures API
- `orders.py`
  - Contains order placement logic
- `validators.py`
  - Validates all user inputs before sending requests
- `logging_config.py`
  - Centralized logging configuration
- `cli.py`
  - CLI entry point and user interaction layer

This separation makes the code reusable, testable and easy to extend.

---

## Assumptions

- This project is intended only for Binance USDT-M Futures Testnet.
- Account settings such as leverage and margin type are assumed to be
  configured beforehand in the testnet account.
- Only MARKET and LIMIT order types are implemented as required.

---

## Disclaimer

This project is created for technical evaluation and learning purposes only.
It should not be used for real trading on live markets.


---

## Author

Name: Premlata  
Email: premlatarajput0001@gmail.com  
GitHub: https://github.com/Premlata-code


