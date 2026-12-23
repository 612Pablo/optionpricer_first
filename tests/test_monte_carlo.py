import numpy as np
import pytest
from black_scholes import bs_price
from monte_carlo import mc_price, simulate_gbm_paths


@pytest.mark.parametrize("option_type", ["call", "put"])
def test_proche_de_black_scholes(option_type):
    price, std_error, _ = mc_price(100, 100, 1, 0.05, 0.2, option_type, seed=42)
    bs = bs_price(100, 100, 1, 0.05, 0.2, option_type)
    assert abs(price - bs) < 4 * std_error


def test_erreur_divisee_par_deux_si_4x_plus_de_simulations():
    _, err_1, _ = mc_price(100, 100, 1, 0.05, 0.2, n_sims=50_000, seed=1)
    _, err_2, _ = mc_price(100, 100, 1, 0.05, 0.2, n_sims=200_000, seed=2)
    assert err_1 / err_2 == pytest.approx(2, rel=0.05)


def test_meme_seed_meme_prix():
    a = mc_price(100, 100, 1, 0.05, 0.2, seed=7)[0]
    b = mc_price(100, 100, 1, 0.05, 0.2, seed=7)[0]
    assert a == b


def test_trajectoires_gbm():
    paths = simulate_gbm_paths(100, 1, 0.05, 0.2, n_steps=10, n_paths=100_000, seed=42)
    assert paths.shape == (11, 100_000)
    assert np.all(paths[0] == 100)
    assert paths[-1].mean() == pytest.approx(100 * np.exp(0.05), abs=0.3)