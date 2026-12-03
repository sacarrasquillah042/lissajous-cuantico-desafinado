"""Pruebas de consistencia física. Ejecutar con:  pytest -q"""
import numpy as np
import pytest

from lissajous_q import (Lissajous, base_oa, coef_lissajous, energias, delta_ef,
                         evolucionar, fase_predicha, fidelidad, fisher_cuantica)


def test_base_ortonormal():
    x = np.linspace(-12, 12, 4001)
    dx = x[1] - x[0]
    ph = base_oa(30, x, 2.0)[:31]
    G = ph @ ph.T * dx
    assert np.abs(G - np.eye(31)).max() < 1e-10


@pytest.mark.parametrize("N,p,q", [(10, 1, 1), (8, 1, 2), (5, 2, 3)])
def test_normalizacion(N, p, q):
    S = Lissajous(N, p, q)
    rho = S.densidad(coef_lissajous(N, p, q, np.pi / 5))
    assert abs(rho.sum() * S.dA - 1) < 1e-6


def test_corriente_sin_divergencia():
    S = Lissajous(10, 1, 1)
    rho, Jx, Jy = S.densidad_y_corriente(coef_lissajous(10, 1, 1, np.pi / 4))
    div = np.gradient(Jx, S.x, axis=1) + np.gradient(Jy, S.y, axis=0)
    assert np.abs(div).max() / np.hypot(Jx, Jy).max() < 1e-2


def test_estatico_sin_corriente():
    S = Lissajous(10, 1, 1)
    rho, Jx, Jy = S.densidad_y_corriente(coef_lissajous(10, 1, 1, 0.0))
    assert np.hypot(Jx, Jy).max() < 1e-10 * rho.max()


@pytest.mark.parametrize("N,p,q,dx,dy", [(10, 1, 1, 0.01, 0.0), (8, 1, 2, 0.01, 0.0),
                                         (5, 2, 3, 0.003, -0.002)])
def test_precesion_exacta(N, p, q, dx, dy):
    """El estado desafinado sigue siendo de Lissajous con phi(t) = phi0 + delta_ef t / q."""
    c0 = coef_lissajous(N, p, q, 0.0)
    E = energias(N, p, q, dx, dy)
    for t in np.linspace(0, 300, 31):
        ct = evolucionar(c0, E, t)
        pred = coef_lissajous(N, p, q, fase_predicha(0.0, p, q, dx, dy, t))
        assert 1 - fidelidad(pred, ct) < 1e-12


def test_delta_ef():
    assert delta_ef(2, 3, 0.003, -0.002) == pytest.approx(0.012)


def test_fisher_cuantica_isotropo():
    """Para 1:1 con |xi| = 1, F_Q = N (estado coherente SU(2))."""
    for N in (5, 10, 20, 40):
        assert fisher_cuantica(N, 1, 1, 0.0) == pytest.approx(N)
