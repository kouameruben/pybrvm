"""
pybrvm -- Python package for BRVM stock market data
Author: Kouame Ruben

The missing Python package for the BRVM (Bourse Regionale des Valeurs Mobilieres).
Equivalent Python of the R package BRVM by Koffi-Fredysessie.

Usage:
    import pybrvm
    
    # Get stock list
    stocks = pybrvm.get_tickers()
    
    # Get historical prices
    df = pybrvm.get_stock("SNTS")
    
    # Get market summary
    market = pybrvm.get_market_summary()
    
    # Get stock statistics
    stats = pybrvm.get_statistics("SNTS")
"""

__version__ = "0.1.0"
__author__ = "Kouame Ruben"

from pybrvm.stocks import get_stock, get_tickers, get_market_summary
from pybrvm.statistics import get_statistics
from pybrvm.dividends import get_dividends

__all__ = [
    "get_stock",
    "get_tickers",
    "get_market_summary",
    "get_statistics",
    "get_dividends",
]
