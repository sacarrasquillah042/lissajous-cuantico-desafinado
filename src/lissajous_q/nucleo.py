"""Núcleo físico: oscilador armónico 2D anisótropo y estados de Lissajous por proyección.

Unidades: hbar = m = omega_0 = 1. Convención: omega_x = q, omega_y = p (p, q coprimos).
El estado de Lissajous de N "cuantos de Lissajous" vive en el subespacio degenerado
{|pK, q(N-K)>, K = 0..N} y tiene coeficientes (Russo 2024, Ec. 155)

    c_K ∝ [ (qN)! / ((pK)! (q(N-K))!) ]^{1/2} xi^K ,   xi = |xi| e^{-i q phi}.
"""
import numpy as np
from scipy.special import gammaln


# ----------------------------------------------------------------------------
# Oscilador 1D
# ----------------------------------------------------------------------------
def base_oa(nmax, x, w):
    """Autofunciones normalizadas phi_0..phi_{nmax+1} del oscilador 1D de frecuencia w.

    Usa la recurrencia estable phi_{n+1} = sqrt(2/(n+1)) xi phi_n - sqrt(n/(n+1)) phi_{n-1}.
    Devuelve nmax+2 funciones (la última sirve para las derivadas).
    """
    xi = np.sqrt(w) * x
    phi = np.zeros((nmax + 2,) + np.shape(x))
    phi[0] = (w / np.pi) ** 0.25 * np.exp(-xi ** 2 / 2)
    phi[1] = np.sqrt(2.0) * xi * phi[0]
    for n in range(1, nmax + 1):
        phi[n + 1] = np.sqrt(2.0 / (n + 1)) * xi * phi[n] - np.sqrt(n / (n + 1)) * phi[n - 1]
    return phi


def dbase_oa(phi, w):
    """Derivadas d(phi_n)/dx con operadores escalera:
    sqrt(w) [ sqrt(n/2) phi_{n-1} - sqrt((n+1)/2) phi_{n+1} ]."""
    nmax = phi.shape[0] - 2
    d = np.zeros_like(phi[: nmax + 1])
    for n in range(nmax + 1):
        term_menos = np.sqrt(n / 2) * phi[n - 1] if n > 0 else 0.0
        d[n] = np.sqrt(w) * (term_menos - np.sqrt((n + 1) / 2) * phi[n + 1])
    return d


# ----------------------------------------------------------------------------
# Estado de Lissajous
# ----------------------------------------------------------------------------
def coef_lissajous(N, p, q, phi, modulo=1.0):
    """Coeficientes normalizados c_K (K = 0..N) del estado de Lissajous cuántico."""
    K = np.arange(N + 1)
    logw = 0.5 * (gammaln(q * N + 1) - gammaln(p * K + 1) - gammaln(q * (N - K) + 1)) + K * np.log(modulo)
    c = np.exp(logw - logw.max()) * np.exp(-1j * q * phi * K)
    return c / np.linalg.norm(c)


class Lissajous:
    """Precalcula las bases del caso (N, p, q) en una malla cuadrada [-L, L]^2."""

    def __init__(self, N, p, q, L=None, npts=301):
        self.N, self.p, self.q = N, p, q
        if L is None:
            P = np.abs(coef_lissajous(N, p, q, 0.0)) ** 2
            Km = P @ np.arange(N + 1)
            A = np.sqrt((2 * p * Km + 1) / q)
            B = np.sqrt((2 * q * (N - Km) + 1) / p)
            L = 1.1 * max(A, B) + 3.0
        self.L = L
        self.x = np.linspace(-L, L, npts)
        self.y = np.linspace(-L, L, npts)
        self.dA = (self.x[1] - self.x[0]) * (self.y[1] - self.y[0])
        K = np.arange(N + 1)
        fx = base_oa(p * N, self.x, q)  # omega_x = q
        fy = base_oa(q * N, self.y, p)  # omega_y = p
        dfx = dbase_oa(fx, q)
        dfy = dbase_oa(fy, p)
        self.A, self.dA_ = fx[p * K], dfx[p * K]            # (N+1, nx)
        self.B, self.dB_ = fy[q * (N - K)], dfy[q * (N - K)]  # (N+1, ny)

    def psi(self, c):
        """Psi(x, y) en la malla, indexada [iy, ix]."""
        return np.einsum("k,ky,kx->yx", c, self.B, self.A)

    def densidad(self, c):
        return np.abs(self.psi(c)) ** 2

    def densidad_y_corriente(self, c):
        """rho = |Psi|^2 y J = Im(Psi* grad Psi) (hbar = m = 1)."""
        Ps = self.psi(c)
        dPx = np.einsum("k,ky,kx->yx", c, self.B, self.dA_)
        dPy = np.einsum("k,ky,kx->yx", c, self.dB_, self.A)
        rho = np.abs(Ps) ** 2
        Jx = np.imag(np.conj(Ps) * dPx)
        Jy = np.imag(np.conj(Ps) * dPy)
        return rho, Jx, Jy


def curva_clasica(N, p, q, phi, c=None, t=None):
    """Curva clásica x = A cos(q t), y = B cos(p t - phi) con la energía media del estado."""
    if c is None:
        c = coef_lissajous(N, p, q, phi)
    K = np.arange(N + 1)
    P = np.abs(c) ** 2
    nx, ny = p * (P @ K), q * (N - P @ K)
    A, B = np.sqrt((2 * nx + 1) / q), np.sqrt((2 * ny + 1) / p)
    if t is None:
        t = np.linspace(0, 2 * np.pi, 1500)
    return A * np.cos(q * t), B * np.cos(p * t - phi)


# ----------------------------------------------------------------------------
# Dinámica con desafinación
# ----------------------------------------------------------------------------
def energias(N, p, q, dx=0.0, dy=0.0):
    """E_K para omega_x = q + dx, omega_y = p + dy (unidades hbar*omega_0)."""
    K = np.arange(N + 1)
    nx, ny = p * K, q * (N - K)
    return (q + dx) * (nx + 0.5) + (p + dy) * (ny + 0.5)


def delta_ef(p, q, dx, dy):
    """Desafinación efectiva delta_ef = p*dx - q*dy."""
    return p * dx - q * dy


def evolucionar(c0, E, t):
    """Evolución exacta en la base de energía: c_K(t) = c_K(0) exp(-i E_K t)."""
    return c0 * np.exp(-1j * E * t)


def fase_predicha(phi0, p, q, dx, dy, t):
    """Predicción analítica: phi(t) = phi0 + delta_ef t / q."""
    return phi0 + delta_ef(p, q, dx, dy) * t / q


def fidelidad(a, b):
    return np.abs(np.vdot(a, b)) ** 2
