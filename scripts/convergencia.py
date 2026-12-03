"""Tabla de convergencia numérica respecto a la malla espacial.

Para cada número de puntos de malla npts calcula, en el caso 1:1:
  - error de normalización |∫rho - 1|,
  - tolerancia Delta phi_tol (D = 0.2, phi0 = 0),
  - información de Fisher de posición en phi = pi/4,
y la diferencia relativa respecto a la malla más fina.

Uso:  python scripts/convergencia.py [--N 10 20]
Salida: resultados/convergencia.json y una tabla en pantalla (copiable a LaTeX).
"""
import argparse
import json
from pathlib import Path

import numpy as np

from lissajous_q import Lissajous, coef_lissajous, tolerancia_fase, fisher_pos

RAIZ = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, nargs="+", default=[10, 20])
    ap.add_argument("--npts", type=int, nargs="+", default=[121, 181, 261, 361, 501])
    a = ap.parse_args()

    filas = []
    for N in a.N:
        ref = None
        for npts in sorted(a.npts, reverse=True):
            S = Lissajous(N, 1, 1, npts=npts)
            norma = abs(S.densidad(coef_lissajous(N, 1, 1, 0.3)).sum() * S.dA - 1)
            tol = tolerancia_fase(S, 0.0, umbral=0.2, n=181)[0]
            F = fisher_pos(S, np.pi / 4)
            if ref is None:
                ref = (tol, F)
            filas.append(dict(N=N, npts=npts, dx=float(S.x[1] - S.x[0]), err_norma=norma,
                              tol=tol, rel_tol=abs(tol / ref[0] - 1), F=F, rel_F=abs(F / ref[1] - 1)))
    filas.sort(key=lambda f: (f["N"], f["npts"]))
    print(f"{'N':>3} {'npts':>5} {'dx':>7} {'|norma-1|':>10} {'Δφ_tol':>8} {'rel':>9} {'F_pos':>8} {'rel':>9}")
    for f in filas:
        print(f"{f['N']:3d} {f['npts']:5d} {f['dx']:7.4f} {f['err_norma']:10.1e} {f['tol']:8.4f} "
              f"{f['rel_tol']:9.1e} {f['F']:8.4f} {f['rel_F']:9.1e}")
    out = RAIZ / "resultados"
    out.mkdir(exist_ok=True)
    (out / "convergencia.json").write_text(json.dumps(filas, indent=2))


if __name__ == "__main__":
    main()
