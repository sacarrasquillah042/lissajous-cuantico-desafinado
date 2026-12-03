"""Genera el código QR del póster apuntando a una URL (por defecto, el repositorio).

Uso:  python scripts/generar_qr.py https://github.com/<usuario>/lissajous-cuantico-desafinado
"""
import sys
from pathlib import Path

import segno

url = sys.argv[1] if len(sys.argv) > 1 else "https://github.com/sacarrasquillah042/lissajous-cuantico-desafinado"
destino = Path(__file__).resolve().parents[1] / "poster" / "figuras" / "qr.png"
segno.make(url, error="m").save(destino, scale=20, border=2, dark="black", light="white")
print("QR ->", url, "\nguardado en", destino)
