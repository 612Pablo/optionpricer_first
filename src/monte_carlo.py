import numpy as np
from black_scholes import bs_price


def simulate_gbm_paths(S, T, r, sigma, n_steps, n_paths, seed=None):
    """Simule des trajectoires GBM : une ligne par date, une colonne par trajectoire."""
    rng = np.random.default_rng(seed)
    dt = T / n_steps
    Z = rng.standard_normal((n_steps, n_paths))
    increments = (r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z
    log_paths = np.vstack([np.zeros(n_paths), np.cumsum(increments, axis=0)])
    return S * np.exp(log_paths)


def mc_price(S, K, T, r, sigma, option_type="call", n_sims=100_000, seed=None):
    """Renvoie le prix Monte-Carlo, l'erreur standard et l'intervalle à 95 %."""
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T et sigma doivent être strictement positifs")
    if n_sims < 2:
        raise ValueError("n_sims doit être au moins égal à 2")

    # Le payoff dépend seulement du prix final : un seul pas suffit
    ST = simulate_gbm_paths(S, T, r, sigma, 1, n_sims, seed)[-1]

    if option_type == "call":
        payoffs = np.maximum(ST - K, 0)
    elif option_type == "put":
        payoffs = np.maximum(K - ST, 0)
    else:
        raise ValueError("option_type doit être 'call' ou 'put'")

    discounted = np.exp(-r * T) * payoffs
    price = discounted.mean()
    std_error = discounted.std(ddof=1) / np.sqrt(n_sims)
    ci = (price - 1.96 * std_error, price + 1.96 * std_error)
    return price, std_error, ci


if __name__ == "__main__":
    price, std_error, ci = mc_price(100, 100, 1, 0.05, 0.2, seed=42)
    print(f"Monte-Carlo     : {price:.4f}")
    print(f"Erreur standard : {std_error:.4f}")
    print(f"IC 95 %         : [{ci[0]:.4f} ; {ci[1]:.4f}]")
    print(f"Black-Scholes   : {bs_price(100, 100, 1, 0.05, 0.2):.4f}")