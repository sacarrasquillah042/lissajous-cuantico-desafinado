"""Métricas: distancia de variación total e información de Fisher."""
import numpy as np

from .nucleo import coef_lissajous


def tv(r1, r2, dA):
    """Distancia de variación total D = 1/2 ∫ |rho1 - rho2| dA, en [0, 1]."""
    return 0.5 * np.abs(r1 - r2).sum() * dA


def tolerancia_fase(S, phi0, umbral=0.2, dphi_max=np.pi / 2, n=61):
    """Giro de fase Delta phi para el cual D(rho(phi0), rho(phi0 + Delta phi)) alcanza el umbral."""
    N, p, q = S.N, S.p, S.q
    dphis = np.linspace(0, dphi_max, n)
    r0 = S.densidad(coef_lissajous(N, p, q, phi0))
    D = np.array([tv(r0, S.densidad(coef_lissajous(N, p, q, phi0 + d)), S.dA) for d in dphis])
    return float(np.interp(umbral, D, dphis)), dphis, D


def fisher_pos(S, ph):
    """Información de Fisher clásica de una detección de posición respecto a phi."""
    N, p, q = S.N, S.p, S.q
    c = coef_lissajous(N, p, q, ph)
    K = np.arange(N + 1)
    Ps = S.psi(c)
    dPs = S.psi(-1j * q * K * c)  # d/dphi de los coeficientes
    rho = np.abs(Ps) ** 2
    drho = 2 * np.real(np.conj(Ps) * dPs)
    m = rho > 1e-14 * rho.max()
    return float(np.sum(drho[m] ** 2 / rho[m]) * S.dA)


def fisher_cuantica(N, p, q, ph):
    """Información de Fisher cuántica de un estado puro: F_Q = 4 q^2 Var(K)."""
    c = coef_lissajous(N, p, q, ph)
    K = np.arange(N + 1)
    P = np.abs(c) ** 2
    return float(4 * q ** 2 * (P @ K ** 2 - (P @ K) ** 2))
