# optionpricer_first

# Option Pricer

Pricer d'options européennes (call et put) en Python, avec la formule analytique de Black-Scholes.

## Installation

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Utilisation

```powershell
.venv\Scripts\python src\black_scholes.py
```

Exemple : pour S = 100, K = 100, T = 1 an, r = 5 % et σ = 20 %, le call vaut 10,4506 et le put 5,5735.

## Tests

```powershell
.venv\Scripts\python -m pytest
```

## Hypothèses

- Volatilité et taux sans risque constants
- Pas de dividende
- Exercice européen (à maturité uniquement)