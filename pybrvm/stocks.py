"""
stocks.py -- Stock data: tickers, prices, market summary
Sources: stockanalysis.com, sikafinance.com
"""

import pandas as pd
from datetime import datetime
from pybrvm.client import fetch_page, parse_number, parse_fr_number

# Mapping: stockanalysis ticker => sikafinance code
SIKA_CODES = {
    "SNTS": "SNTS.sn", "ORAC": "ORAC.ci", "SGBC": "SGBC.ci", "ECOC": "ECOC.ci",
    "SIBC": "SIBC.ci", "SLBC": "SLBC.ci", "UNLC": "UNLC.ci", "ETIT": "ETIT.tg",
    "CBIBF":"CBIBF.bf","BICC": "BICC.ci", "STBC": "STBC.ci", "BOAC": "BOAC.ci",
    "NSBC": "NSBC.ci", "BOAB": "BOAB.bj", "CFAC": "CFAC.ci", "BICB": "BICB.bj",
    "ORGT": "ORGT.tg", "BOAS": "BOAS.sn", "BOABF":"BOABF.bf","SPHC": "SPHC.ci",
    "ONTBF":"ONTBF.bf","SOGC": "SOGC.ci", "CIEC": "CIEC.ci", "TTLC": "TTLC.ci",
    "PALC": "PALC.ci", "SHEC": "SHEC.ci", "BOAM": "BOAM.ml", "SDSC": "SDSC.ci",
    "SDCC": "SDCC.ci", "PRSC": "PRSC.ci", "SEMC": "SEMC.ci", "FTSC": "FTSC.ci",
    "UNXC": "UNXC.ci", "SMBC": "SMBC.ci", "TTLS": "TTLS.sn", "STAC": "STAC.ci",
    "NTLC": "NTLC.ci", "NEIC": "NEIC.ci", "SAFC": "SAFC.ci", "BNBC": "BNBC.ci",
}

# French names
BRVM_NAMES = {
    "SNTS": "SONATEL", "ORAC": "ORANGE CI", "SGBC": "SGBCI", "ECOC": "ECOBANK CI",
    "SIBC": "SIB", "SLBC": "SOLIBRA", "UNLC": "UNILEVER CI", "ETIT": "ECOBANK TG",
    "CBIBF": "CORIS BANK INTL", "BICC": "BICICI", "STBC": "SITAB", "BOAC": "BOA CI",
    "NSBC": "NSIA BANQUE", "BOAB": "BOA BENIN", "CFAC": "CFAO MOTORS CI",
    "BICB": "BIIC BENIN", "ORGT": "ORAGROUP TG", "BOAS": "BOA SENEGAL",
    "BOABF": "BOA BURKINA FASO", "SPHC": "SAPH CI", "ONTBF": "ONATEL BF",
    "SOGC": "SOGB CI", "CIEC": "CIE CI", "TTLC": "TOTALENERGIES CI",
    "PALC": "PALM CI", "SHEC": "VIVO ENERGY CI", "BOAM": "BOA MALI",
    "SDSC": "AGL (ex-BOLLORE)", "SDCC": "SODECI", "PRSC": "TRACTAFRIC MOTORS CI",
    "SEMC": "CROWN SIEM", "FTSC": "FILTISAC CI", "UNXC": "UNIWAX CI",
    "SMBC": "SMB CI", "TTLS": "TOTAL SENEGAL",
}

BRVM_SECTORS = {
    "SNTS": "Telecom", "ORAC": "Telecom", "SGBC": "Banque", "ECOC": "Banque",
    "SIBC": "Banque", "SLBC": "Industrie", "UNLC": "Industrie", "ETIT": "Banque",
    "CBIBF": "Banque", "BICC": "Banque", "STBC": "Industrie", "BOAC": "Banque",
    "NSBC": "Banque", "BOAB": "Banque", "CFAC": "Distribution", "BICB": "Banque",
    "ORGT": "Banque", "BOAS": "Banque", "BOABF": "Banque", "SPHC": "Agriculture",
    "ONTBF": "Telecom", "SOGC": "Agriculture", "CIEC": "Services publics",
    "TTLC": "Energie", "PALC": "Agriculture", "SHEC": "Energie", "BOAM": "Banque",
    "SDSC": "Transport", "SDCC": "Services publics", "PRSC": "Distribution",
    "SEMC": "Assurance", "FTSC": "Industrie", "UNXC": "Industrie", "SMBC": "Banque",
    "TTLS": "Energie",
}


def get_tickers():
    """
    Get the list of all BRVM tickers with company info.
    
    Returns
    -------
    pd.DataFrame
        DataFrame with columns: ticker, company, sector
        
    Examples
    --------
    >>> import pybrvm
    >>> tickers = pybrvm.get_tickers()
    >>> print(tickers.head())
    """
    records = []
    for ticker in sorted(BRVM_NAMES.keys()):
        records.append({
            "ticker": ticker,
            "company": BRVM_NAMES.get(ticker, ticker),
            "sector": BRVM_SECTORS.get(ticker, "Autres"),
        })
    return pd.DataFrame(records)


def get_market_summary():
    """
    Get current market summary for all BRVM stocks from stockanalysis.com.
    
    Returns
    -------
    pd.DataFrame
        DataFrame with: ticker, company, sector, price, market_cap, change_pct, revenue
        
    Examples
    --------
    >>> import pybrvm
    >>> market = pybrvm.get_market_summary()
    >>> print(market.head())
    """
    url = "https://stockanalysis.com/list/ivory-coast-stock-exchange/"
    soup = fetch_page(url)
    
    table = soup.find("table")
    if not table:
        raise ConnectionError("Could not fetch market data from stockanalysis.com")
    
    records = []
    for row in table.find_all("tr")[1:]:
        cols = row.find_all("td")
        if len(cols) >= 7:
            link = cols[1].find("a")
            ticker = link.text.strip() if link else cols[1].get_text(strip=True)
            records.append({
                "ticker": ticker,
                "company": BRVM_NAMES.get(ticker, cols[2].get_text(strip=True)),
                "sector": BRVM_SECTORS.get(ticker, "Autres"),
                "price": parse_number(cols[4].get_text(strip=True)),
                "market_cap": parse_number(cols[3].get_text(strip=True)),
                "change_pct": parse_number(cols[5].get_text(strip=True)),
                "revenue": parse_number(cols[6].get_text(strip=True)),
            })
    
    df = pd.DataFrame(records)
    return df[df["price"].notna()].reset_index(drop=True)


def get_stock(ticker, source="sikafinance"):
    """
    Get historical OHLCV prices for a BRVM stock.
    
    Parameters
    ----------
    ticker : str
        BRVM ticker symbol (e.g., 'SNTS', 'BOAC', 'BICC')
    source : str
        Data source: 'sikafinance' (default)
        
    Returns
    -------
    pd.DataFrame
        DataFrame with columns: date, open, high, low, close, volume
        
    Examples
    --------
    >>> import pybrvm
    >>> df = pybrvm.get_stock("SNTS")
    >>> print(df.tail())
    """
    ticker = ticker.upper().strip()
    
    sika_code = SIKA_CODES.get(ticker)
    if not sika_code:
        available = ", ".join(sorted(SIKA_CODES.keys()))
        raise ValueError(f"Ticker '{ticker}' not found. Available: {available}")
    
    url = f"https://www.sikafinance.com/marches/historiques/{sika_code}"
    soup = fetch_page(url)
    
    table = soup.find("table")
    if not table:
        raise ConnectionError(f"No price data found for {ticker} on sikafinance.com")
    
    records = []
    for row in table.find_all("tr")[1:]:
        cols = [td.get_text(strip=True) for td in row.find_all("td")]
        if len(cols) >= 6:
            try:
                date = datetime.strptime(cols[0].strip(), "%d/%m/%Y").date()
                records.append({
                    "date": date,
                    "close": parse_fr_number(cols[1]),
                    "low": parse_fr_number(cols[2]),
                    "high": parse_fr_number(cols[3]),
                    "open": parse_fr_number(cols[4]),
                    "volume": parse_fr_number(cols[5]),
                })
            except (ValueError, IndexError):
                continue
    
    if not records:
        raise ConnectionError(f"No price records parsed for {ticker}")
    
    df = pd.DataFrame(records).dropna(subset=["close"])
    df = df.sort_values("date").reset_index(drop=True)
    df["ticker"] = ticker
    return df
