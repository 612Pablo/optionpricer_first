import numpy as np
import pytest
from black_scholes import bs_price


def test_valeurs_de_reference():
    assert bs_price(100, 100, 1, 0.05, 0.2, "call") == pytest.approx(10.4506, abs=1e-4)
    assert bs_price(100, 100, 1, 0.05, 0.2, "put") == pytest.approx(5.5735, abs=1e-4)


def test_parite_call_put():
    S, K, T, r, sigma = 100, 110, 0.5, 0.03, 0.25
    call = bs_price(S, K, T, r, sigma, "call")
    put = bs_price(S, K, T, r, sigma, "put")
    assert call - put == pytest.approx(S - K * np.exp(-r * T))


def test_parametre_invalide():
    with pytest.raises(ValueError):
        bs_price(100, 100, 1, 0.05, -0.2)