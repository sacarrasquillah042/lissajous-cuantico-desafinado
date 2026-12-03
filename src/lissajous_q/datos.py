"""Simulación de "fotos ruidosas": histogramas de M detecciones de posición."""
import numpy as np

from .nucleo import Lissajous, coef_lissajous


class TablaDensidades:
    """Densidades binneadas precalculadas en una rejilla fina de fases.

    Cada imagen tiene bins x bins píxeles; se obtiene sumando sub x sub puntos de la malla.
    """

    def __init__(self, N=10, p=1, q=1, bins=48, sub=3, n_fases=1441, phi_max=None):
        self.N, self.p, self.q, self.bins = N, p, q, bins
        self.phi_max = np.pi / q if phi_max is None else phi_max
        self.S = Lissajous(N, p, q, npts=bins * sub)
        self.fases = np.linspace(0, self.phi_max, n_fases)
        tab = np.empty((n_fases, bins, bins))
        for i, ph in enumerate(self.fases):
            r = self.S.densidad(coef_lissajous(N, p, q, ph))
            r = r.reshape(bins, sub, bins, sub).sum((1, 3))
            tab[i] = r / r.sum()
        self.tab = tab

    def indice(self, ph):
        return int(np.clip(np.rint(ph / self.phi_max * (len(self.fases) - 1)), 0, len(self.fases) - 1))

    def muestra(self, ph, M, rng):
        """Histograma de M detecciones (multinomial) para la fase ph."""
        P = self.tab[self.indice(ph)].ravel()
        return rng.multinomial(M, P).reshape(self.bins, self.bins)

    def fisher_binneada(self):
        """Información de Fisher por detección de la imagen binneada, en cada fase de la rejilla."""
        dtab = np.gradient(self.tab, self.fases, axis=0)
        with np.errstate(divide="ignore", invalid="ignore"):
            F = np.where(self.tab > 1e-15, dtab ** 2 / self.tab, 0.0).sum((1, 2))
        return F

    def mle(self, H):
        """Estimador de máxima verosimilitud de phi sobre la rejilla de fases."""
        logt = np.log(np.clip(self.tab.reshape(len(self.fases), -1), 1e-300, None))
        return self.fases[np.argmax(logt @ H.ravel())]


def generar_dataset(tabla, n, M, rng, escala=50.0):
    """Pares (imagen normalizada, fase) con fase uniforme en [0, phi_max)."""
    X = np.empty((n, 1, tabla.bins, tabla.bins), np.float32)
    y = rng.uniform(0, tabla.phi_max, n).astype(np.float32)
    for i in range(n):
        X[i, 0] = tabla.muestra(y[i], M, rng) / M * escala
    return X, y
