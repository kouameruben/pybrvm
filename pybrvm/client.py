"""
client.py -- HTTP client for BRVM data sources
"""

import requests
import urllib3
from bs4 import BeautifulSoup

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0",
    "Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

DEFAULT_TIMEOUT = 20


def fetch_page(url, timeout=DEFAULT_TIMEOUT):
    """Fetch a web page and return BeautifulSoup object."""
    resp = requests.get(url, headers=HEADERS, verify=False, timeout=timeout)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "html.parser")


def fetch_text(url, timeout=DEFAULT_TIMEOUT):
    """Fetch a web page and return raw text."""
    resp = requests.get(url, headers=HEADERS, verify=False, timeout=timeout)
    resp.raise_for_status()
    return resp.text


def parse_number(text):
    """Parse number from various formats: '29,000', '2.90T', '6.84%'."""
    if not text or text.strip() in ("-", "n/a", "N/A", ""):
        return None
    text = text.strip().replace(",", "").replace("%", "").replace("\xa0", "").replace(" ", "")
    multiplier = 1
    if text.endswith("T"):
        multiplier = 1e12; text = text[:-1]
    elif text.endswith("B"):
        multiplier = 1e9; text = text[:-1]
    elif text.endswith("M"):
        multiplier = 1e6; text = text[:-1]
    elif text.endswith("K"):
        multiplier = 1e3; text = text[:-1]
    try:
        return float(text) * multiplier
    except ValueError:
        return None


def parse_fr_number(text):
    """Parse French-formatted number: '29 000' => 29000."""
    if not text or text.strip() in ("-", ""):
        return None
    text = text.strip().replace("\xa0", "").replace(" ", "").replace(",", ".").replace("%", "")
    try:
        return float(text)
    except ValueError:
        return None
