"""
statistics.py -- Fundamental statistics for BRVM stocks
Source: stockanalysis.com
"""

import re
import pandas as pd
from pybrvm.client import fetch_page, parse_number


def get_statistics(ticker):
    """
    Get fundamental statistics for a BRVM stock from stockanalysis.com.
    
    Parameters
    ----------
    ticker : str
        BRVM ticker symbol (e.g., 'SNTS', 'BOAC')
        
    Returns
    -------
    dict
        Dictionary with: pe_ratio, forward_pe, pb_ratio, roe_pct, eps,
        beta, rsi_14, book_value, div_yield_pct, dividend, market_cap, etc.
        
    Examples
    --------
    >>> import pybrvm
    >>> stats = pybrvm.get_statistics("SNTS")
    >>> print(f"PE: {stats['pe_ratio']}, Div Yield: {stats['div_yield_pct']}%")
    """
    ticker = ticker.upper().strip()
    stats = {"ticker": ticker}
    
    # Page 1: Statistics
    url = f"https://stockanalysis.com/quote/brvm/{ticker}/statistics/"
    soup = fetch_page(url)
    
    for table in soup.find_all("table"):
        for row in table.find_all("tr"):
            cells = row.find_all("td")
            if len(cells) == 2:
                key = cells[0].get_text(strip=True).lower()
                val = cells[1].get_text(strip=True)
                
                mapping = {
                    "pe ratio": "pe_ratio",
                    "forward pe": "forward_pe",
                    "pb ratio": "pb_ratio",
                    "ps ratio": "ps_ratio",
                    "book value per share": "book_value",
                    "earnings per share (eps)": "eps",
                }
                
                for pattern, field in mapping.items():
                    if key == pattern:
                        stats[field] = parse_number(val)
                
                if "return on equity" in key:
                    stats["roe_pct"] = parse_number(val)
                elif "return on assets" in key:
                    stats["roa_pct"] = parse_number(val)
                elif key.startswith("beta"):
                    stats["beta"] = parse_number(val)
                elif "relative strength" in key:
                    stats["rsi_14"] = parse_number(val)
                elif key == "market cap":
                    stats["market_cap"] = parse_number(val)
                elif key == "revenue":
                    stats["revenue"] = parse_number(val)
                elif key == "net income":
                    stats["net_income"] = parse_number(val)
                elif "52-week" in key and "change" in key:
                    stats["price_change_52w"] = parse_number(val)
    
    # Extract dividend from page text
    text = soup.get_text(separator=" ")
    for pattern in [
        r'Dividend\s+([\d,]+(?:\.\d+)?)\s*(?:XOF)?\s*\(([\d.]+)%\)',
        r'([\d,]+(?:\.\d+)?)\s*\(([\d.]+)%\)',
    ]:
        m = re.search(pattern, text)
        if m:
            yield_val = parse_number(m.group(2))
            if yield_val and 0.5 < yield_val < 20:
                stats["dividend"] = parse_number(m.group(1))
                stats["div_yield_pct"] = yield_val
                break
    
    # Page 2: Dividend page (if yield still missing)
    if not stats.get("div_yield_pct"):
        try:
            url2 = f"https://stockanalysis.com/quote/brvm/{ticker}/dividend/"
            soup2 = fetch_page(url2)
            text2 = soup2.get_text(separator=" ")
            
            for pattern in [
                r'Dividend\s+Yield\s+([\d.]+)\s*%',
                r'yield\s+of\s+([\d.]+)\s*%',
                r'Yield\s+([\d.]+)%',
            ]:
                m = re.search(pattern, text2, re.IGNORECASE)
                if m:
                    stats["div_yield_pct"] = parse_number(m.group(1))
                    break
            
            for pattern in [
                r'Annual\s+Dividend\s+([\d,]+(?:\.\d+)?)\s*XOF',
                r'annual\s+dividend\s+of\s+([\d,]+(?:\.\d+)?)\s*XOF',
            ]:
                m = re.search(pattern, text2, re.IGNORECASE)
                if m:
                    stats["dividend"] = parse_number(m.group(1))
                    break
        except Exception:
            pass
    
    return stats
