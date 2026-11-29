# Risk Ghost Stock - Portfolio Risk Analyzer

#### Video Demo: <URL HERE>

#### Description:

Risk Ghost Stock Analyzer is a command-line tool that shows retail investors the hidden risk in their stock portfolio. Most portfolio apps only show how much money you put in each stock. Risk Ghost shows how much risk each stock is actually causing, how many days it would take to exit each position, and what it would cost in slippage to sell it.

The idea came from a simple observation. A portfolio can look diversified because money is spread across many stocks, but still be concentrated because one volatile stock, or two correlated stocks, are driving most of the risk. For example, META can be 45% of your money but 59% of your risk. That extra hidden risk is what I call the Ghost. Risk Ghost makes the Ghost visible.

I built this as my final project for CS50P. I am a third-year Computer Science student, and I used what I learned in my Statistics course about covariance, correlation, and variance to build the core logic. I wanted a tool that I could actually use for my own portfolio, which has both Indian stocks from NSE and US stocks from NASDAQ, without needing a Bloomberg terminal.

### How to Run

Before running project you should have portfolio.csv file with project.py in same folder.

Run command: `python project.py`

`portfolio.csv` has two columns: stock name and shares owned. For example:

```
Stock names,No. of shares holds
meta,10
nvidia,5
reliance,20
```

The program fetches the last 60 days of live prices and volumes from Yahoo Finance, calculates everything, and prints three tables in the terminal.

### What It Does

**1. Weight vs True Risk Contribution**

This is the main table. For each stock it shows Weight % and Risk %.

Risk % is calculated with Euler decomposition. Portfolio variance is `w^T * Cov * w`, where `w` is the weight vector and `Cov` is the covariance matrix of daily returns. The risk contribution of each stock is its weight times its marginal contribution to portfolio volatility, divided by total volatility. The contributions sum to 100%, so the user can directly compare weight and risk.

A stock is flagged as **High Risk Contributor** when `Risk % - Weight % >= 10`. It is flagged as **Low Risk** when the difference is `<= -5`. Otherwise it is **Normal**.

After the table, if the top 2 stocks together make up `>= 60%` of total risk, the program prints a warning about concentration. If no stock is far above its weight, it prints that the portfolio is well-balanced.

**2. Liquidity and Market Impact**

For each stock it shows Shares, Average Daily Volume (ADV), Days to Exit, and Slippage %.

Days to Exit is `Shares / (0.20 * ADV)`, with a minimum of 1.0 day. I use only 20% of ADV because selling a large part of daily volume would crash the price. This is a standard prudence rule used by institutions. The 1.0 day floor is for retail reality in India, where settlement is T+1, so even one share takes a day.

Slippage is `0.05 + 0.5 * volatility * sqrt(Shares / ADV)`. The 0.05% is the base cost for brokerage, taxes, and spread. The second part grows with volatility and with how large my position is compared to daily volume. This is a simplified version of the Almgren-Chriss market impact model, adapted for retail.

**3. Equal Risk Rebalance Suggestion**

This table suggests new weights so that each stock contributes equal risk. The formula is `New Weight = Old Weight * (Target Risk / Current Risk)`, then normalized to sum to 1. It is unlevered and simple, unlike institutional risk parity which uses leverage. It is a suggestion, not financial advice.

The program also prints portfolio daily and annualized volatility, and the historical 60-day max drawdown for each stock.

## Currency Note

Risk Ghost does NOT convert currency.

- If you mix Indian stocks (`RELIANCE.NS`, `TATASTEEL.NS`) in ₹ and US stocks (`AAPL`, `MSTR`) in $, the portfolio value and Weight % are calculated by adding ₹ + $ directly, with no USD/INR conversion.
- This is intentional for 【entity-CS50¦canonical_name=CS50】 scope - to keep the code simple and explainable.

What is still correct without conversion:
- Daily Returns % - currency-invariant, a 2% move is 2% in any currency
- Volatility %, Correlation, Risk Contribution % - all based on returns, so they are also currency-invariant

What is NOT correct without conversion:
- Portfolio Value in ₹ or $
- Weight % when mixing ₹ and $ stocks
- Rebalance % when mixing ₹ and $ stocks

For a real-world portfolio, use only one currency at a time - either all `.NS` Indian stocks, or all US stocks. Do not mix them if you want Weight % to be accurate.

### Files in ~/project

- `project.py` - The main program. Contains all logic and the `main()` function that runs the CLI.
- `test_project.py` - Pytest tests for 7 functions. Tests use fixed inputs so they run offline without internet, except `load_data` which tests the offline fallback.
- `requirements.txt` - Lists `numpy`, `pandas`, `yfinance`, and `pytest` - the only third-party packages needed.
- `README.md` - This file.
- `portfolio.csv` - Sample portfolio used in the demo. Must have header `Stock,Shares`.

`project.py` contains 8 functions:

- `calculate_risk_contribution(weights, cov_matrix)` - Returns risk contribution % for each stock. Returns zeros if portfolio variance is 0.
- `calculate_market_impact(shares_owned, adv, volatility)` - Returns (slippage %, days to exit). Raises ValueError for negative shares, ADV <= 0, or negative volatility. Returns (0.0, 0.0) if shares == 0.
- `rebalance_to_equal_risk(risk_contributions, weights)` - Returns suggested equal-risk weights. Raises ValueError if inputs are empty. Uses 0.01 for non-positive RC to avoid division by zero.
- `calculate_max_drawdown(prices)` - Returns the worst peak-to-trough fall in %. Returns 0.0 if 1 or fewer prices.
- `load_portfolio(filepath)` - Reads `portfolio.csv`. Supports friendly names like `meta`, `reliance`, `tata motors` via `STOCK_MAP`, and also accepts any ticker directly like `AAPL` or `RELIANCE.NS`. The fallback lowercases the name, so `MSTR` becomes `mstr` for display but ticker stays `MSTR`. Raises ValueError if no stocks found.
- `save_csv(filename, df)` - Writes a DataFrame to CSV with Date as first column in YYYY-MM-DD format. Used to save `prices.csv` and `volumes.csv`.
- `load_data(tickers)` - Fetches live data with `yfinance` for 60 days. If live fetch fails, it tries to load cached `prices.csv` and `volumes.csv`. If those are missing, it exits with an error asking to connect to internet.
- `main()` - Parses `sys.argv[1]` as portfolio file, runs the full diagnostic, prints the 3 tables.

### Design Choices I Debated

**Why 60 days, not 365 days?** 60 days captures recent volatility and recent correlation. 365 days would mix old market regimes with new ones. For a retail diagnostic that is meant to be checked weekly, recent risk matters more than old risk.

**Why live data from yfinance, not a static CSV?** A risk tool that uses old prices is misleading. The CLI always fetches the latest data on every run. The CSV files are only a fallback for offline testing, not the primary source.

**Why not predict prices?** Risk Ghost does not predict whether a stock will go up or down. It only measures how much risk a stock is causing today. Prediction is a different problem and would need a machine learning model. This project is quantitative finance and applied statistics, not AI.

**Why CLI, not a website?** For CS50P, a CLI is easier to test and to explain. The core functions are pure and testable. In the next version I plan to keep the same functions and add a Streamlit web app with Matplotlib charts and Monte Carlo simulation for future risk, so the same logic can be used by anyone in a browser.

**Why floor Days to Exit at 1.0?** Early versions showed 0.01 days for small positions, which looked like a bug. In real retail trading, even a small sell takes one day to settle. The floor makes the output honest for retail users.

**Why 10% diff and 60% top-2 thresholds?** These are my retail-friendly thresholds, not institutional rules. Hedge funds use VaR limits and stress tests. I chose 10% and 60% because a retail investor can understand them at a glance. I adapted institutional models (Euler, Almgren-Chriss) for retail use.

### Testing

I wrote `test_project.py` with Pytest. It has 7 tests:

- `test_calculate_risk_contribution` - Checks equal weights give 50/50 risk, and zero covariance gives zeros.
- `test_calculate_market_impact` - Checks ValueError for negative inputs, (0.0, 0.0) for 0 shares, and exact values (0.37, 1.0) and (0.76, 2.5) for known inputs.
- `test_rebalance_to_equal_risk` - Checks ValueError for empty inputs, and that [80, 20] risk with [0.5, 0.5] weights rebalances to [0.2, 0.8].
- `test_calculate_max_drawdown` - Checks 0.0 for empty / single / rising prices, and -25.0 for 100 -> 120 -> 90.
- `test_load_portfolio` - Checks friendly name `apple` -> `AAPL` and direct ticker `MSTR`, and ValueError for empty file.
- `test_save_csv` - Checks exact CSV output format.
- `test_load_data` - Checks offline fallback to `prices.csv` / `volumes.csv` and SystemExit when no cache exists.

Run with: `pytest test_project.py`

### Future Work

After CS50P, I plan to add a Streamlit interface, Matplotlib charts for Weight vs Risk, and Monte Carlo simulation to estimate Value at Risk. After that, I plan to write a short research paper comparing Risk Ghost with Risk Parity, Euler decomposition, and Almgren-Chriss models, and showing where those models miss retail constraints.
