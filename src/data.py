import yfinance as yf

prices = yf.download(["SPY", "TLT"], start="2020-01-01", end="2021-01-01", auto_adjust=True)["Close"]

print(prices.head())
