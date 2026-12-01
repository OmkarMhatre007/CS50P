# Risk Ghost - Portfolio Risk Analyzer

#### Video Demo: https://youtu.be/lsedk29AxrI?si=5419E3LZmBWH4ZK_

#### Description:

Risk Ghost - Portfolio Risk Analyzer is a command-line tool that shows the hidden risk inside a stock portfolio. Most portfolio apps only show how much money you put in each stock. Risk Ghost shows how much of the total risk each stock actually causes, how many days it would take to exit each position, and what selling could cost in slippage.

The idea came from a simple observation: a portfolio can look diversified by weight and still be concentrated by risk. In one of my test portfolios, NVDA was only 13.9% of the money but 43.0% of the risk. In a more extreme test, it was 84.0% of the money and 98.1% of the risk, and exiting it would take 4.0 days. I call this risk you cannot see in the weights the "Ghost". I built this for CS50P using what I learned in Statistics about variance and covariance. These test portfolios are made up, not real fund holdings.

*Risk Ghost is an educational tool. It uses historical data, does not predict prices, and is not financial advice.*

### How to Run

1. `pip install -r requirements.txt`
2. Put a `portfolio.csv` file next to `project.py`. The first row is a header and is skipped. Each other row has a stock name and a share count:

```
Stock names,No. of shares holds
nvidia,5
reliance,20
AAPL,15
```

3. Run `python project.py` (or `python project.py other_file.csv`).

Friendly names like `nvidia` are converted to tickers with a dictionary in the code. Any ticker such as `AAPL` or `RELIANCE.NS` also works because it fetch stock with any valid ticker name from Yfinance. The program downloads about 60 trading days of prices and volumes from Yahoo Finance and prints the results.

### What It Prints

**1. Weight vs True Risk Contribution.** Risk % uses Euler decomposition: each stock's weight times its marginal contribution to portfolio volatility, based on the covariance matrix of daily returns. The values add up to 100%. A stock is flagged *High Risk Contribution* if `Risk % - Weight % >= 10` and *Low Risk* if it is `<= -5`. If the top 2 stocks carry 60% or more of the risk, a concentration warning is printed.

**2. Liquidity and Market Impact.** Days to Exit is `Shares / (0.20 * ADV)` with a minimum of 1.0 day, assuming I can sell only 20% of daily volume. Slippage is `0.05 + 0.5 * volatility * sqrt(Shares / ADV)`, a simplified square-root impact model.

**3. Lower-Risk Weight Suggestion.** For each stock, `New Weight = Old Weight * (Target Risk / max(Current Risk, Target Risk * 0.25))`, where the target is `100 / number of stocks`, then the weights are normalized to sum to 1. It is a one-step heuristic, so the result is closer to balanced risk, not exactly equal.

It also prints portfolio volatility (daily and annualized) and each stock's max drawdown.

### Files

- `project.py` - the program and `main()`.
- `test_project.py` - 7 Pytest tests that run offline.
- `requirements.txt` - `numpy`, `pandas`, `yfinance`, `pytest`.
- `portfolio.csv` - the sample portfolio. `prices.csv` and `volumes.csv` are created automatically as an offline cache.

Functions in `project.py`:

- `calculate_risk_contribution(weights, cov_matrix)` - risk % per stock.
- `calculate_market_impact(shares_owned, adv, volatility)` - returns `(slippage %, days to exit)`. Raises `ValueError` for bad inputs.
- `rebalance_to_lower_risk(risk_contributions, weights)` - the suggested weights.
- `calculate_max_drawdown(prices)` - worst fall from a peak, in %.
- `load_portfolio(filepath)` - reads the CSV and converts names to tickers.
- `save_csv(filename, df)` - saves downloaded data with dates as `YYYY-MM-DD`.
- `load_data(tickers)` - live download, with a fallback to the saved CSV files.
- `main()` - runs the full diagnostic.

### Design Choices

**Risk contribution, not just volatility.** A stock's own volatility does not say how it affects the whole portfolio. The covariance matrix captures both volatility and how stocks move together.

**60 days of live data.** Recent risk matters most for a diagnostic checked often. The trade-off is that about 60 returns is a small sample.

**The rebalance bug.** My first version was called `rebalance_to_equal_risk` and replaced non-positive risk values with 0.01. On an 8-stock test, XOM and KO had slightly negative risk, so the suggestion gave them 52.0% and 47.4%, which created the very concentration the tool should find. I fixed it with `max(rc, target_rc * 0.25)`, limiting any weight to a 4x increase. The highest suggestion in that test became 22.1%. I also renamed the function to `rebalance_to_lower_risk`, because it does not give exactly equal risk.

**1.0 day minimum for Days to Exit.** Positions requiring less than a full day of trading volume to liquidate are rounded up to 1.0 day for clarity.

**No currency conversion.** Returns-based numbers (volatility, correlation, risk %) stay valid in any currency, but portfolio value and weights add prices directly. Use one currency per portfolio.

**No price prediction.** Risk Ghost only measures current risk.

### Testing

`test_project.py` has one test per function. Examples: equal weights with no correlation give 50/50 risk, `(10000, 100000, 0.02)` gives slippage 0.37 and 1.0 day, a drawdown of `100 -> 120 -> 90` gives -25.0, and a negative risk input to the rebalance still gives weights that sum to 1 with no weight above 0.95. `test_load_data` blocks `yfinance` and uses a temporary folder to test the offline fallback. Run with `pytest test_project.py`.

### Limitations and Future Work

The numbers use historical data, and correlations usually rise in a real crash, so real crash risk can be worse. Missing days are filled when markets have different holidays. With only 2 stocks, the top-2 warning always appears. Next I plan to add charts, a web interface, currency conversion, and stress tests with a proper risk-parity optimizer.
