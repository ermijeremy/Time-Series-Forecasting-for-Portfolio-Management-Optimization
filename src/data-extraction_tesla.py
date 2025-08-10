import yfinance as yf
import pandas as pd

tsla = yf.Ticker('tsla')
hist = tsla.history(start='2015-08-1',end='2025-08-31')

df = pd.DataFrame(hist)
df['Date'] = df.index\

df.to_csv("C:/Users/hp/Desktop/Kifya/Week_11/Data/raw/TESLA_ROW.csv", index=False)