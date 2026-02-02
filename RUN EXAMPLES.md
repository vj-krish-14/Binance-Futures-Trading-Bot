## RUN EXAMPLES

# MARKET ORDER
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

# Logs
logs/bot.log


# Assumptions

---

## 9️⃣ Sample Log Entries (Attach These)

```txt
INFO | trading_bot | Placing order: BTCUSDT BUY MARKET qty=0.001 price=None
INFO | trading_bot | Order response: {'orderId': 12345678, 'status': 'FILLED', ...}

INFO | trading_bot | Placing order: BTCUSDT SELL LIMIT qty=0.001 price=60000
INFO | trading_bot | Order response: {'orderId': 87654321, 'status': 'NEW', ...}
