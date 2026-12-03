# Manuscrito (examen final)

Artículo IMRaD en español, LaTeX (pdfLaTeX). Fuente: `main.tex`; figuras en `figuras/`.

Antes de compilar la versión final:

1. Copiar la figura de estimación generada por el script:
   `cp ../resultados/fig_estimacion_delta_11_N10.pdf figuras/`
2. Reemplazar cada `\PEND{...}` (texto en rojo) con los valores de `../resultados/*.json`.
   No debe quedar ninguno: `grep -n PEND main.tex`.

En Overleaf: subir `main.tex` y la carpeta `figuras/`; compilador pdfLaTeX.
