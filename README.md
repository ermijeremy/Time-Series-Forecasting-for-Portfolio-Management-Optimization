# GMF — Time Series Forecasting for Portfolio Management

**Project objective**  
Develop and evaluate time-series forecasting models and an optimization pipeline to improve portfolio allocation for GMF Investments. Focus assets: TSLA (high-growth stock), BND (bond ETF), and SPY (S&P 500 ETF). Deliver forecasts, an optimal allocation (Efficient Frontier), and a backtest of a recommended strategy.

---

## Project overview
This repository contains the end-to-end work for Week 11: fetching financial data, cleaning & EDA, constructing forecasting models (ARIMA & LSTM), producing forecasts (6–12 months), performing portfolio optimization (Modern Portfolio Theory), and simple strategy backtesting.

**Key outputs**
- Cleaned datasets (`data/clean/`)
- Notebooks with EDA and stationarity analysis
- Forecasting scripts and trained model artifacts
- Portfolio optimization results and backtest plots
- A short executive report / investment memo for the committee

---

## Repository structure
├── src/
│ ├── data_extraction_tesla.py # download data via yfinance
│ ├── data_extraction_spy.py
│ └── data_extraction_bnd.py
├── notebooks/
│ ├── 01_data_cleaning.ipynb
│ ├── 02_eda.ipynb
│ └── 03_seasonal_volatility.ipynb
├── data/
│ ├── raw/
│ └── clean/
├── .gitignore
├── README.md
└── requirements.txt



---

## How to run (quickstart)
1. Create virtual env:
   ```bash
   python -m venv myenv
   source .venv/scripts/activate
   pip install -r requirements.txt
