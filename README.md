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

## Pricer Monte-Carlo

Simule le prix final de l'action avec un mouvement brownien géométrique (GBM), puis calcule le prix de l'option, l'erreur standard et un intervalle de confiance à 95 %.

```powershell
.venv\Scripts\python src\monte_carlo.py
```

Le notebook `notebooks/Monte_Carlo.ipynb` montre la convergence vers le prix Black-Scholes : l'erreur diminue en 1/√N.


## Tests

```powershell
.venv\Scripts\python -m pytest
```

## Hypothèses

- Volatilité et taux sans risque constants
- Pas de dividende
- Exercice européen (à maturité uniquement)