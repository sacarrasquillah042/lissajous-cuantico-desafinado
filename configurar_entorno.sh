#!/usr/bin/env bash
# Crea el entorno virtual .venv e instala dependencias (sin Anaconda).
set -euo pipefail
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
$PY -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip wheel
pip install -r requirements.txt
python -m ipykernel install --user --name lissajous-q --display-name "Python (lissajous-q)"
python - <<'PYEOF'
import torch, numpy, scipy
print("numpy", numpy.__version__, "| scipy", scipy.__version__, "| torch", torch.__version__)
print("CUDA disponible:", torch.cuda.is_available(),
      "|", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "usando CPU")
PYEOF
echo "Listo. Activa el entorno con:  source .venv/bin/activate"
