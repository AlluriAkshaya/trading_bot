# Binance Futures Testnet Trading Bot

A simple CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet.

## Setup

Install dependencies:

pip install -r requirements.txt

Add API keys to .env

## Run MARKET order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run LIMIT order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Logs

Logs are saved in:

logs/bot.log