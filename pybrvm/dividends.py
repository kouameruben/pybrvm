"""
dividends.py -- Dividend history for BRVM stocks
Source: stockanalysis.com
"""

import pandas as pd
from datetime import datetime
from pybrvm.client import fetch_page, parse_number


def get_dividends(ticker):
    """
    Get dividend history for a BRVM stock.
    
    Parameters
    ----------
    ticker : str
        BRVM ticker symbol (e.g., 'SNTS', 'BOAC')
        
    Returns
    -------
    pd.DataFrame
        DataFrame with: ex_date, amount_xof, record_date, pay_date
        
    Examples
    --------
    >>> import pybrvm
    >>> divs = pybrvm.get_dividends("SNTS")
    >>> print(divs)
    """
    ticker = ticker.upper().strip()
    url = f"https://stockanalysis.com/quote/brvm/{ticker}/dividend/"
    soup = fetch_page(url)
    
    table = soup.find("table")
    if not table:
        return pd.DataFrame(columns=["ex_date", "amount_xof", "record_date", "pay_date"])
    
    records = []
    for row in table.find_all("tr")[1:]:
        cols = [td.get_text(strip=True) for td in row.find_all("td")]
        if len(cols) >= 4:
            try:
                # Cols: Ex-Dividend Date, Cash Amount, Record Date, Pay Date
                amount_text = cols[1].replace("XOF", "").replace(",", "").strip()
                records.append({
                    "ex_date": cols[0],
                    "amount_xof": parse_number(amount_text),
                    "record_date": cols[2],
                    "pay_date": cols[3],
                })
            except (ValueError, IndexError):
                continue
    
    df = pd.DataFrame(records)
    if len(df) > 0:
        df["ticker"] = ticker
    return df
