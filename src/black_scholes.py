import numpy as np
from scipy.stats import norm


def bs_price(S, K, T, r, sigma, option_type="call"):
    """Prix Black-Scholes d'une option européenne sans dividende.

    S : spot, K : strike, T : maturité en années,
    r : taux sans risque continu, sigma : volatilité annuelle.
    """
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        raise ValueError("S, K, T et sigma doivent être strictement positifs")

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    if option_type == "call":
        return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    if option_type == "put":
        return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)
    raise ValueError("option_type doit être 'call' ou 'put'")

    

if __name__ == "__main__":
    call = bs_price(100, 100, 1, 0.05, 0.2, "call")
    put = bs_price(100, 100, 1, 0.05, 0.2, "put")
    print(f"Call : {call:.4f}")
    print(f"Put  : {put:.4f}")