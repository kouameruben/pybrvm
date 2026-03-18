# pybrvm -- Python Package for BRVM Stock Market Data

> **Le package Python manquant pour la BRVM.** Accedez aux cotations, statistiques et dividendes de la Bourse Regionale des Valeurs Mobilieres (Afrique de l'Ouest) directement depuis Python.

![Python](https://img.shields.io/badge/Python_3.8+-3776AB?style=flat&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Pourquoi ce package ?

Il existe un excellent [package R](https://github.com/Koffi-Fredysessie/BRVM) pour acceder aux donnees BRVM, mais **aucun equivalent Python**. `pybrvm` comble ce vide pour les data scientists, fintechs et investisseurs qui travaillent en Python.

**Sources de donnees :**
- [stockanalysis.com](https://stockanalysis.com/list/ivory-coast-stock-exchange/) -- Prix, fondamentaux, statistiques
- [sikafinance.com](https://www.sikafinance.com/) -- Cours historiques OHLCV

---

## Installation

```bash
# Depuis GitHub
pip install git+https://github.com/kouameruben/pybrvm.git

# Ou cloner et installer localement
git clone https://github.com/kouameruben/pybrvm.git
cd pybrvm
pip install -e .
```

---

## Utilisation

```python
import pybrvm

# Liste des tickers BRVM
tickers = pybrvm.get_tickers()
print(tickers)
#   ticker       company        sector
# 0   BICC       BICICI         Banque
# 1   BOAC       BOA CI         Banque
# 2   SNTS       SONATEL        Telecom

# Resume du marche (live)
market = pybrvm.get_market_summary()
print(market[["ticker", "company", "price", "change_pct"]].head())

# Cours historiques d'une action
snts = pybrvm.get_stock("SNTS")
print(snts.tail())
#         date   close     low    high    open  volume ticker
# 25 2026-03-17  28995   28950   29000   28950   12684   SNTS

# Statistiques fondamentales
stats = pybrvm.get_statistics("SNTS")
print(f"PE: {stats['pe_ratio']}, ROE: {stats['roe_pct']}%, Div: {stats['div_yield_pct']}%")

# Historique des dividendes
divs = pybrvm.get_dividends("SNTS")
print(divs)
```

---

## Exemple : Analyse technique rapide

```python
import pybrvm

df = pybrvm.get_stock("SNTS")

# Moyennes mobiles
df["MA20"] = df["close"].rolling(20).mean()

# RSI
delta = df["close"].diff()
gain = delta.where(delta > 0, 0).rolling(14).mean()
loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
df["RSI"] = 100 - (100 / (1 + gain / loss))

print(df[["date", "close", "MA20", "RSI"]].tail())
```

---

## API Reference

| Fonction | Retour | Description |
|----------|--------|-------------|
| `get_tickers()` | DataFrame | Liste des tickers BRVM avec nom et secteur |
| `get_market_summary()` | DataFrame | Toutes les actions du jour (prix, market cap, variation) |
| `get_stock(ticker)` | DataFrame | Cours historiques OHLCV |
| `get_statistics(ticker)` | dict | PE, ROE, P/B, dividend yield, RSI, beta, EPS |
| `get_dividends(ticker)` | DataFrame | Historique des dividendes |

---

## Structure

```
pybrvm/
+-- pybrvm/
|   +-- __init__.py         # Package exports
|   +-- client.py           # HTTP client (SSL, parsing)
|   +-- stocks.py           # get_stock, get_tickers, get_market_summary
|   +-- statistics.py       # get_statistics
|   +-- dividends.py        # get_dividends
+-- tests/
|   +-- test_pybrvm.py      # Tests unitaires
+-- examples/
|   +-- example_usage.py    # Demo complete
+-- setup.py
+-- pyproject.toml
+-- README.md
+-- LICENSE
```

---

## Tests

```bash
python tests/test_pybrvm.py
# ou
python -m pytest tests/
```

---

## Contribuer

Les contributions sont les bienvenues ! Fork le repo, cree une branche, et soumets une PR.

```bash
git clone https://github.com/kouameruben/pybrvm.git
cd pybrvm
pip install -e ".[dev]"
python tests/test_pybrvm.py
```

---

## Auteur

**Kouame Ruben** -- Senior Data Analyst | Investisseur BRVM actif
- Inspire par le [package R BRVM](https://github.com/Koffi-Fredysessie/BRVM) de Koffi-Fredysessie
- [LinkedIn](https://www.linkedin.com/in/ruben-kouame/) | [GitHub](https://github.com/kouameruben)

## Licence

MIT License -- Utilisation libre, attribution appreciee.
