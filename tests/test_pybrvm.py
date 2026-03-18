"""
test_pybrvm.py -- Basic tests for pybrvm package
Run: python -m pytest tests/
"""

import sys
sys.path.insert(0, ".")

import pybrvm
import pandas as pd


def test_get_tickers():
    """Test that get_tickers returns a DataFrame with expected columns."""
    df = pybrvm.get_tickers()
    assert isinstance(df, pd.DataFrame)
    assert len(df) > 20
    assert "ticker" in df.columns
    assert "company" in df.columns
    assert "sector" in df.columns
    assert "SNTS" in df["ticker"].values
    print(f"  [OK] get_tickers: {len(df)} tickers")


def test_get_market_summary():
    """Test market summary scraping."""
    try:
        df = pybrvm.get_market_summary()
        assert isinstance(df, pd.DataFrame)
        assert len(df) > 10
        assert "price" in df.columns
        print(f"  [OK] get_market_summary: {len(df)} stocks")
    except ConnectionError:
        print("  [SKIP] get_market_summary: no internet")


def test_get_stock():
    """Test historical prices scraping."""
    try:
        df = pybrvm.get_stock("SNTS")
        assert isinstance(df, pd.DataFrame)
        assert len(df) > 0
        assert "close" in df.columns
        assert "date" in df.columns
        print(f"  [OK] get_stock('SNTS'): {len(df)} rows")
    except ConnectionError:
        print("  [SKIP] get_stock: no internet")


def test_get_statistics():
    """Test statistics scraping."""
    try:
        stats = pybrvm.get_statistics("SNTS")
        assert isinstance(stats, dict)
        assert "ticker" in stats
        assert stats["ticker"] == "SNTS"
        print(f"  [OK] get_statistics('SNTS'): {len(stats)} fields")
    except ConnectionError:
        print("  [SKIP] get_statistics: no internet")


def test_get_dividends():
    """Test dividend scraping."""
    try:
        df = pybrvm.get_dividends("SNTS")
        assert isinstance(df, pd.DataFrame)
        print(f"  [OK] get_dividends('SNTS'): {len(df)} records")
    except ConnectionError:
        print("  [SKIP] get_dividends: no internet")


def test_invalid_ticker():
    """Test that invalid ticker raises ValueError."""
    try:
        pybrvm.get_stock("INVALID")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "not found" in str(e).lower()
        print(f"  [OK] invalid ticker raises ValueError")


if __name__ == "__main__":
    print("Running pybrvm tests...\n")
    test_get_tickers()
    test_get_market_summary()
    test_get_stock()
    test_get_statistics()
    test_get_dividends()
    test_invalid_ticker()
    print("\nAll tests passed!")
