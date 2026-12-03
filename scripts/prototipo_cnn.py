"""Prototipo: estimar la fase phi de un estado de Lissajous a partir de M detecciones de posición.

Compara una CNN con el estimador de máxima verosimilitud (MLE) y con la cota de Cramér-Rao
(CRB = 1/sqrt(M F), F = información de Fisher por detección de la imagen binneada).

Uso:
    python scripts/prototipo_cnn.py                 # valores por defecto (N=10, 1:1, M=2000)
    python scripts/prototipo_cnn.py --epocas 40 --ntrain 60000
Salidas en resultados/: cnn_fase.pt, cnn_vs_mle.json
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

from lissajous_q.datos import TablaDensidades, generar_dataset

RAIZ = Path(__file__).resolve().parents[1]


def red(bins):
    lado = bins // 8
    return nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        nn.Flatten(), nn.Linear(64 * lado * lado, 128), nn.ReLU(), nn.Linear(128, 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=10)
    ap.add_argument("--p", type=int, default=1)
    ap.add_argument("--q", type=int, default=1)
    ap.add_argument("--M", type=int, default=2000, help="detecciones por imagen")
    ap.add_argument("--bins", type=int, default=48)
    ap.add_argument("--ntrain", type=int, default=30000)
    ap.add_argument("--nval", type=int, default=3000)
    ap.add_argument("--epocas", type=int, default=25)
    ap.add_argument("--lote", type=int, default=128)
    ap.add_argument("--ntest", type=int, default=500, help="repeticiones por fase de prueba")
    ap.add_argument("--semilla", type=int, default=0)
    a = ap.parse_args()

    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("dispositivo:", dev, torch.cuda.get_device_name(0) if dev.type == "cuda" else "")
    torch.manual_seed(a.semilla)
    rng = np.random.default_rng(a.semilla)
    out = RAIZ / "resultados"
    out.mkdir(exist_ok=True)

    t0 = time.time()
    tabla = TablaDensidades(a.N, a.p, a.q, bins=a.bins)
    Xtr, ytr = generar_dataset(tabla, a.ntrain, a.M, rng)
    Xva, yva = generar_dataset(tabla, a.nval, a.M, rng)
    print(f"datos listos en {time.time() - t0:.1f} s")

    modelo = red(a.bins).to(dev)
    opt = torch.optim.Adam(modelo.parameters(), lr=1e-3)
    Xtr_t, ytr_t = torch.from_numpy(Xtr), torch.from_numpy(ytr)
    Xva_t, yva_t = torch.from_numpy(Xva).to(dev), torch.from_numpy(yva).to(dev)
    for ep in range(a.epocas):
        modelo.train()
        perm = torch.randperm(a.ntrain)
        for i in range(0, a.ntrain, a.lote):
            idx = perm[i:i + a.lote]
            xb, yb = Xtr_t[idx].to(dev), ytr_t[idx].to(dev)
            loss = ((modelo(xb).squeeze(1) - yb) ** 2).mean()
            opt.zero_grad()
            loss.backward()
            opt.step()
        modelo.eval()
        with torch.no_grad():
            rmse = ((modelo(Xva_t).squeeze(1) - yva_t) ** 2).mean().sqrt().item()
        print(f"época {ep + 1:2d}  RMSE val = {rmse:.4f} rad")
    torch.save(modelo.state_dict(), out / "cnn_fase.pt")

    # Comparación en fases fijas
    F = tabla.fisher_binneada()
    filas = []
    for ph in tabla.phi_max * np.array([1, 2, 3, 4]) / 8:
        H = np.array([tabla.muestra(ph, a.M, rng) for _ in range(a.ntest)])
        Xt = torch.from_numpy((H / a.M * 50.0)[:, None].astype(np.float32)).to(dev)
        with torch.no_grad():
            est_cnn = modelo(Xt).squeeze(1).cpu().numpy()
        est_mle = np.array([tabla.mle(h) for h in H])
        crb = 1 / np.sqrt(a.M * F[tabla.indice(ph)])
        fila = dict(phi=float(ph),
                    rmse_cnn=float(np.sqrt(np.mean((est_cnn - ph) ** 2))),
                    rmse_mle=float(np.sqrt(np.mean((est_mle - ph) ** 2))),
                    crb=float(crb))
        filas.append(fila)
        print(f"phi={ph:.4f}  CNN={fila['rmse_cnn']:.4f}  MLE={fila['rmse_mle']:.4f}  CRB={crb:.4f}")

    meta = dict(vars(a), dispositivo=str(dev), torch=torch.__version__, numpy=np.__version__,
                rmse_val_final=rmse, tiempo_s=time.time() - t0, resultados=filas)
    (out / "cnn_vs_mle.json").write_text(json.dumps(meta, indent=2))
    print("guardado en", out)


if __name__ == "__main__":
    main()
