import yfinance as yf

import pandas as pd

msft = yf.Ticker("MSFT")

long_term_hist = msft.history(period="5y", interval="1wk")

print(long_term_hist.head())