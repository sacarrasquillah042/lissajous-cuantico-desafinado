"""Estimar la desafinación efectiva delta_ef a partir de "fotos" tomadas en varios instantes.

Modelo: phi(t) = phi0 + delta_ef t / q (precesión exacta). En cada instante t_j se registran M
detecciones de posición; se estima phi_j (MLE o CNN) y se ajusta una recta ponderada
phi_j = a + s t_j, con pesos M F(phi_j). Entonces delta_ef = q s.

Cota de Cramér-Rao para (phi0, s): I = M sum_j F(phi_j) [[1, t_j], [t_j, t_j^2]],
Var(delta_ef) >= q^2 [I^{-1}]_{ss}.

Uso:
    python scripts/estimar_delta.py                         # 1:1, N=10, delta_ef=0.01
    python scripts/estimar_delta.py --cnn resultados/cnn_fase.pt
    python scripts/estimar_delta.py --p 1 --q 2 --N 8       # caso anisótropo (solo MLE)
Salidas en resultados/: estimacion_delta*.json y fig_estimacion_delta*.pdf
"""
import argparse
import json
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from lissajous_q.datos import TablaDensidades

RAIZ = Path(__file__).resolve().parents[1]


def ajuste_ponderado(t, ph, w):
    """Recta ph = a + s t por mínimos cuadrados ponderados; devuelve (a, s)."""
    W = w.sum()
    tm, pm = (w * t).sum() / W, (w * ph).sum() / W
    s = (w * (t - tm) * (ph - pm)).sum() / (w * (t - tm) ** 2).sum()
    return pm - s * tm, s


def crb_delta(t, F, M, q):
    I = M * np.array([[F.sum(), (F * t).sum()], [(F * t).sum(), (F * t * t).sum()]])
    return q * np.sqrt(np.linalg.inv(I)[1, 1])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=10)
    ap.add_argument("--p", type=int, default=1)
    ap.add_argument("--q", type=int, default=1)
    ap.add_argument("--bins", type=int, default=48)
    ap.add_argument("--delta", type=float, default=0.01, help="delta_ef real (unidades de omega_0)")
    ap.add_argument("--phi0", type=float, default=None, help="fase inicial (defecto 0.1 phi_max)")
    ap.add_argument("--T", type=float, default=None, help="tiempo total (defecto: barrido de 0.6 phi_max)")
    ap.add_argument("--J", type=int, default=11, help="número de instantes")
    ap.add_argument("--M", type=int, nargs="+", default=[500, 2000, 8000], help="detecciones por foto")
    ap.add_argument("--rep", type=int, default=300, help="repeticiones Monte Carlo")
    ap.add_argument("--cnn", type=str, default=None, help="pesos .pt entrenados con prototipo_cnn.py")
    ap.add_argument("--semilla", type=int, default=1)
    a = ap.parse_args()

    rng = np.random.default_rng(a.semilla)
    t0 = time.time()
    tabla = TablaDensidades(a.N, a.p, a.q, bins=a.bins)
    phmax = tabla.phi_max
    phi0 = 0.1 * phmax if a.phi0 is None else a.phi0
    T = 0.6 * phmax * a.q / abs(a.delta) if a.T is None else a.T
    t = np.linspace(0, T, a.J)
    ph_true = phi0 + a.delta * t / a.q
    if ph_true.min() < 0 or ph_true.max() > phmax:
        raise SystemExit(f"la fase sale de [0, {phmax:.3f}]: reduce T o cambia phi0")
    Fgrid = tabla.fisher_binneada()
    F_true = Fgrid[[tabla.indice(x) for x in ph_true]]

    modelo = None
    if a.cnn:
        import torch
        from lissajous_q.red import red
        dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        modelo = red(a.bins).to(dev)
        modelo.load_state_dict(torch.load(a.cnn, map_location=dev))
        modelo.eval()

    def cnn_fases(H, M):
        import torch
        X = torch.from_numpy((H / M * 50.0)[:, None].astype(np.float32)).to(dev)
        with torch.no_grad():
            return np.clip(modelo(X).squeeze(1).cpu().numpy(), 0, phmax)

    filas, ejemplo = [], None
    for M in a.M:
        est = {"mle": [], "cnn": []}
        for r in range(a.rep):
            H = np.array([tabla.muestra(x, M, rng) for x in ph_true])
            ph_mle = np.array([tabla.mle(h) for h in H])
            w = M * Fgrid[[tabla.indice(x) for x in ph_mle]]
            est["mle"].append(a.q * ajuste_ponderado(t, ph_mle, w)[1])
            if modelo is not None:
                ph_cnn = cnn_fases(H, M)
                w = M * Fgrid[[tabla.indice(x) for x in ph_cnn]]
                est["cnn"].append(a.q * ajuste_ponderado(t, ph_cnn, w)[1])
            if r == 0 and M == a.M[len(a.M) // 2]:
                ejemplo = dict(M=M, ph_mle=ph_mle.tolist(),
                               ph_cnn=ph_cnn.tolist() if modelo is not None else None)
        fila = dict(M=M, crb=float(crb_delta(t, F_true, M, a.q)))
        for k, v in est.items():
            if v:
                v = np.array(v)
                fila[f"media_{k}"] = float(v.mean())
                fila[f"sesgo_{k}"] = float(v.mean() - a.delta)
                fila[f"rmse_{k}"] = float(np.sqrt(np.mean((v - a.delta) ** 2)))
        filas.append(fila)
        txt = f"M={M:5d}  CRB={fila['crb']:.2e}  MLE={fila['rmse_mle']:.2e}"
        if "rmse_cnn" in fila:
            txt += f"  CNN={fila['rmse_cnn']:.2e}"
        print(txt + f"   (delta_ef real = {a.delta:g})")

    sufijo = f"_{a.p}{a.q}_N{a.N}"
    out = RAIZ / "resultados"
    out.mkdir(exist_ok=True)
    meta = dict(vars(a), phi0=phi0, T=T, t=t.tolist(), phi_real=ph_true.tolist(),
                tiempo_s=time.time() - t0, resultados=filas, ejemplo=ejemplo)
    (out / f"estimacion_delta{sufijo}.json").write_text(json.dumps(meta, indent=2))
    figura(a, t, ph_true, F_true, filas, ejemplo, out / f"fig_estimacion_delta{sufijo}.pdf")
    print("guardado en", out)


def figura(a, t, ph_true, F_true, filas, ejemplo, ruta):
    plt.rcParams.update({"font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9,
                         "legend.fontsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "legend.frameon": False, "mathtext.fontset": "cm",
                         "savefig.bbox": "tight", "pdf.fonttype": 42})
    C_MLE, C_CNN, C_REF = "#1f4e9c", "#c2571a", "0.35"
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.8))

    # (a) una realización
    M = ejemplo["M"]
    sig = 1 / np.sqrt(M * F_true)
    ax1.plot(t, ph_true, color=C_REF, lw=1, label=r"$\phi_0+\delta_{\rm ef}t/q$ (exacta)")
    ax1.errorbar(t, ejemplo["ph_mle"], yerr=sig, fmt="o", ms=3.5, color=C_MLE, lw=0.8,
                 capsize=0, label="MLE")
    if ejemplo["ph_cnn"] is not None:
        ax1.plot(t, ejemplo["ph_cnn"], "s", ms=3, mfc="none", color=C_CNN, label="CNN")
    ax1.set_xlabel(r"tiempo $t\ (1/\omega_0)$")
    ax1.set_ylabel(r"fase estimada $\hat\phi$ (rad)")
    ax1.set_title(f"La fase avanza en línea recta (M = {M} por foto)", loc="left")
    ax1.legend(loc="upper left")
    ax1.margins(0.04)
    ax1.text(-0.16, 1.04, "a", transform=ax1.transAxes, fontweight="bold", fontsize=10)

    # (b) error en delta_ef frente a M
    Ms = np.array([f["M"] for f in filas])
    ax2.loglog(Ms, [f["crb"] for f in filas], color=C_REF, lw=1, label="cota de Cramér–Rao")
    ax2.loglog(Ms, [f["rmse_mle"] for f in filas], "o", color=C_MLE, ms=4, label="MLE")
    if "rmse_cnn" in filas[0]:
        ax2.loglog(Ms, [f["rmse_cnn"] for f in filas], "s", mfc="none", color=C_CNN, ms=4, label="CNN")
    ax2.set_xlabel("detecciones por foto $M$")
    ax2.set_ylabel(r"error de $\hat\delta_{\rm ef}$ (RMSE, $\omega_0$)")
    ax2.set_title(r"Error de $\hat\delta_{\rm ef}$ frente a la cota", loc="left")
    ax2.set_xticks(Ms, [f"{m:,}".replace(",", " ") for m in Ms])
    ax2.minorticks_off()
    ax2.margins(x=0.08)
    ys = [v for f in filas for k, v in f.items() if k == "crb" or k.startswith("rmse")]
    ax2.set_ylim(min(ys) / 1.6, max(ys) * 6)   # franja superior libre para la leyenda
    ax2.legend(loc="upper center", ncol=3, handletextpad=0.4, columnspacing=1.0)
    ax2.text(-0.16, 1.04, "b", transform=ax2.transAxes, fontweight="bold", fontsize=10)

    fig.tight_layout(w_pad=2.5)
    fig.savefig(ruta)
    fig.savefig(ruta.with_suffix(".png"), dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    main()
