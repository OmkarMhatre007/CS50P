import sys
import pytest
import numpy as np
import pandas as pd
from project import (
    calculate_risk_contribution,
    calculate_market_impact,
    rebalance_to_lower_risk,
    calculate_max_drawdown,
    load_portfolio,
    save_csv,
    load_data,
)


def test_calculate_risk_contribution():
    weights = [0.5, 0.5]
    cov = [[0.04, 0.0], [0.0, 0.04]]
    rc = calculate_risk_contribution(weights, cov)
    assert np.allclose(rc, [50.0, 50.0])

    zero_cov = [[0.0, 0.0], [0.0, 0.0]]
    assert np.allclose(calculate_risk_contribution(weights, zero_cov), [0.0, 0.0])


def test_calculate_market_impact():
    with pytest.raises(ValueError):
        calculate_market_impact(-10, 100000, 0.02)
    with pytest.raises(ValueError):
        calculate_market_impact(100, 0, 0.02)
    with pytest.raises(ValueError):
        calculate_market_impact(100, 100000, -0.02)

    assert calculate_market_impact(0, 100000, 0.02) == (0.0, 0.0)
    assert calculate_market_impact(10000, 100000, 0.02) == (0.37, 1.0)
    assert calculate_market_impact(50000, 100000, 0.02) == (0.76, 2.5)


def test_rebalance_to_lower_risk():
    with pytest.raises(ValueError):
        rebalance_to_lower_risk([], [])

    rebal = rebalance_to_lower_risk([80.0, 20.0], [0.5, 0.5])
    assert np.allclose(rebal, [0.2, 0.8])

    rebal_hedge = rebalance_to_lower_risk([-5.0, 105.0], [0.5, 0.5])
    assert np.isclose(sum(rebal_hedge), 1.0)
    assert max(rebal_hedge) < 0.95


def test_calculate_max_drawdown():
    assert calculate_max_drawdown([]) == 0.0
    assert calculate_max_drawdown([100.0]) == 0.0
    assert calculate_max_drawdown([100.0, 110.0, 120.0]) == 0.0
    assert calculate_max_drawdown([100.0, 120.0, 90.0, 110.0]) == -25.0


def test_load_portfolio(tmp_path):
    csv_file = tmp_path / "portfolio.csv"
    csv_file.write_text("Stock,Shares\napple,10\nMSTR,5\n", encoding="utf-8")

    names, tickers, shares = load_portfolio(str(csv_file))
    assert names == ["apple", "mstr"]
    assert tickers == ["AAPL", "MSTR"]
    assert shares == [10, 5]

    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("Stock,Shares\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_portfolio(str(empty_file))


def test_save_csv(tmp_path):
    out_file = tmp_path / "test_out.csv"
    dates = pd.to_datetime(["2026-01-01", "2026-01-02"])
    df = pd.DataFrame({"AAPL": [200.0, 205.5], "MSFT": [400.0, 402.0]}, index=dates)

    save_csv(str(out_file), df)
    content = out_file.read_text(encoding="utf-8").splitlines()
    assert content == [
        "Date,AAPL,MSFT",
        "2026-01-01,200.0,400.0",
        "2026-01-02,205.5,402.0",
    ]


def test_load_data(tmp_path, monkeypatch):
    monkeypatch.setitem(sys.modules, "yfinance", None)
    monkeypatch.chdir(tmp_path)

    with pytest.raises(SystemExit):
        load_data(["AAPL"])

    (tmp_path / "prices.csv").write_text("Date,AAPL,MSFT\n2026-01-01,200.0,400.0\n", encoding="utf-8")
    (tmp_path / "volumes.csv").write_text("Date,AAPL,MSFT\n2026-01-01,1000000,2000000\n", encoding="utf-8")

    close, volume = load_data(["AAPL", "MSFT"])
    assert list(close.columns) == ["AAPL", "MSFT"]
    assert close["AAPL"].iloc[0] == 200.0
    assert volume["MSFT"].iloc[0] == 2000000
