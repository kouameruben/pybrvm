"""
example_usage.py -- Quick demo of pybrvm capabilities
Author: Kouame Ruben

Run: python examples/example_usage.py
"""

import sys
sys.path.insert(0, ".")

import pybrvm

print("=" * 60)
print("  pybrvm -- Demo")
print("=" * 60)

# 1. List all tickers
print("\n-- 1. Available tickers --")
tickers = pybrvm.get_tickers()
print(f"   {len(tickers)} stocks available")
print(tickers.head(10).to_string(index=False))

# 2. Market summary (live from stockanalysis.com)
print("\n-- 2. Market summary (live) --")
try:
    market = pybrvm.get_market_summary()
    print(f"   {len(market)} stocks fetched")
    print(market[["ticker", "company", "sector", "price", "change_pct"]].head(10).to_string(index=False))
except Exception as e:
    print(f"   [!] Could not fetch: {e}")

# 3. Historical prices for SONATEL
print("\n-- 3. SONATEL historical prices --")
try:
    snts = pybrvm.get_stock("SNTS")
    print(f"   {len(snts)} trading days")
    print(snts.tail(5).to_string(index=False))
except Exception as e:
    print(f"   [!] Could not fetch: {e}")

# 4. Statistics
print("\n-- 4. SONATEL statistics --")
try:
    stats = pybrvm.get_statistics("SNTS")
    for key in ["pe_ratio", "roe_pct", "div_yield_pct", "rsi_14", "beta", "market_cap"]:
        val = stats.get(key, "n/a")
        print(f"   {key}: {val}")
except Exception as e:
    print(f"   [!] Could not fetch: {e}")

# 5. Dividends
print("\n-- 5. SONATEL dividends --")
try:
    divs = pybrvm.get_dividends("SNTS")
    print(f"   {len(divs)} dividend records")
    print(divs.head().to_string(index=False))
except Exception as e:
    print(f"   [!] Could not fetch: {e}")

print("\n" + "=" * 60)
print("  Demo complete!")
print("=" * 60)
