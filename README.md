# Figuras de Lissajous cuánticas en un oscilador desafinado

Proyecto de **Mecánica Cuántica Avanzada (2026-II)**, Programa de Física, Universidad Distrital Francisco José de Caldas.
Profesor: John Hernán Díaz Forero.
Autores: Sergio A. Carrasquilla H., Camila Pérez A.

Artículo base: E. J. Russo, *Quantum Lissajous Figures via Projection*, [arXiv:2405.12291](https://arxiv.org/abs/2405.12291) (2024).
Versión posterior: E. J. Russo *et al.*, *Lissajous coherent states via projection*, [arXiv:2603.00788](https://arxiv.org/abs/2603.00788) (2026).

## Pregunta de investigación

¿Cómo evoluciona un estado de Lissajous proyectado cuando las frecuencias del oscilador se desafinan ligeramente, cuánta desafinación tolera antes de ser distinguible y con qué precisión puede estimarse a partir de detecciones de posición?

## Resultado central

Con $\omega_x = q\omega_0+\delta_x$ y $\omega_y = p\omega_0+\delta_y$, las componentes $|pK, q(N-K)\rangle$ tienen energía $E_K = E_0 + \hbar\,\delta_{\rm ef} K$, con $\delta_{\rm ef}=p\delta_x-q\delta_y$. El estado **no se destruye: precesa** dentro de la familia de Lissajous,

$$\phi(t)=\phi_0+\frac{\delta_{\rm ef}\,t}{q},\qquad T_{\rm prec}=\frac{2\pi}{|\delta_{\rm ef}|},$$

igual que la curva clásica casi conmensurable (verificado numéricamente a $10^{-16}$ en 1:1, 1:2 y 2:3).

## Estructura

```
src/lissajous_q/     Paquete Python: base de Fock, estados, corriente, dinámica, métricas, datos
notebooks/           Notebook con todas las figuras (reproducción + extensión + póster)
scripts/             Scripts de cálculo (prototipo CNN vs MLE vs Cramér-Rao)
tests/               Pruebas de consistencia física (pytest)
resultados/          Salidas numéricas (JSON); los pesos .pt no se suben
poster/              Póster (Gemini UCF, XeLaTeX) y PDF final
docs/guia_estudio/   Guía de estudio (LaTeX)
docs/explicacion_poster/  Explicación detallada del póster (LaTeX)
docs/guion/          Guion de la exposición (LaTeX)
docs/revision_bibliografica/  Verificación del gap y prompt de búsqueda
articulo/            Manuscrito IMRaD (examen final)
presentacion/        Diapositivas de la sustentación
```

## Instalación (Linux, entorno virtual, sin Anaconda)

Requisitos: Python ≥ 3.10 y `python3-venv` (`sudo apt install python3-venv`).

```bash
git clone https://github.com/sacarrasquillah042/lissajous-cuantico-desafinado.git
cd lissajous-cuantico-desafinado
./configurar_entorno.sh          # crea .venv, instala dependencias y registra el kernel
source .venv/bin/activate
pytest -q                        # pruebas físicas (11)
```

En Linux, `pip install torch` instala la rueda con soporte CUDA; el script informa si usa GPU o CPU.

## Reproducir

| Qué | Comando |
|---|---|
| Pruebas (normalización, ∇·J = 0, precesión exacta, F_Q = N) | `pytest -q` |
| Todas las figuras | `jupyter lab notebooks/lissajous_cuantico.ipynb` → *Run All* (se guardan en `notebooks/figuras/`) |
| CNN vs MLE vs Cramér–Rao (fase en un instante) | `python scripts/prototipo_cnn.py --ntrain 100000 --nval 5000 --epocas 40` |
| Estimación de $\delta_{\rm ef}$ con fotos en varios instantes (1:1) | `python scripts/estimar_delta.py --cnn resultados/cnn_fase.pt` |
| Estimación de $\delta_{\rm ef}$, caso anisótropo 1:2 (solo MLE) | `python scripts/estimar_delta.py --p 1 --q 2 --N 8` |
| Convergencia respecto a la malla | `python scripts/convergencia.py` |
| Póster | compilar `poster/main.tex` con XeLaTeX |

Parámetros por defecto del prototipo: N = 10, razón 1:1, M = 2000 detecciones, imágenes 48×48, 30 000 ejemplos, 25 épocas, Adam (lr = 1e-3), semilla 0.

## Clasificación de resultados

| Resultado | Tipo |
|---|---|
| Estados de Lissajous, densidad, corriente, casos 1:1, 1:2, 2:3 | Reproducción (Russo 2024) |
| Precesión en el caso 1:1 (precesión de Larmor de un estado coherente SU(2)) | Reproducción de resultado conocido |
| Ley $\delta_{\rm ef}=p\delta_x-q\delta_y$ y conservación de la familia para p:q general | Extensión |
| Tolerancia $\Delta\phi_{\rm tol}\propto N^{-1/2}$ con la distancia de variación total | Original |
| Estimación de $\delta_{\rm ef}$ por MLE y CNN frente a Cramér–Rao | Original (aplicación) |

## Estado

- [x] Póster (octubre 2026)
- [x] Guía de estudio, explicación del póster y guion
- [x] Verificación bibliográfica del gap
- [x] Scripts de estimación de $\delta_{\rm ef}$ en el tiempo (MLE + CNN) y de convergencia
- [ ] Manuscrito IMRaD
- [ ] Diapositivas y video

## Uso de inteligencia artificial

Ver [DECLARACION_IA.md](DECLARACION_IA.md).

## Licencia

Código bajo licencia MIT. Los documentos se comparten con fines académicos.
