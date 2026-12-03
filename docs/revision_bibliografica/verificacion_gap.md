# Verificación del gap (2 de diciembre de 2026)

Búsqueda: arXiv, Google Scholar, APS, IOP, Optica, con las palabras clave del archivo `prompt_verificacion_gap.md`.
La búsqueda fue amplia, no sistemática; se complementa con una segunda verificación independiente.

## Trabajos clave

| Trabajo | Tipo | Qué hace | G1 dinámica | G2 tolerancia | G3 estimación |
|---|---|---|---|---|---|
| Russo, arXiv:2405.12291 (2024) | Estados proyectados | Artículo base; estados estacionarios con razón exacta | no | no | no |
| Russo et al., arXiv:2603.00788 (2026) | Estados proyectados | Casos isótropo y anisótropo coprimo; vórtice por la condición J≠0, ∇·J=0; sin desafinación ni evolución temporal | no | no | no |
| Keski-Rahkonen, Ruhanen, Heller, Räsänen, arXiv:1911.09729 (PRL 2019) | Eigenestados | Cicatrices de Lissajous cerca de razones conmensurables; se debilitan al crecer δ; sin dinámica | parcial (análogo) | no | no |
| Lin, Lu, Huang, Chen, PRE 85, 046217 (2012); Chen y Huang, J. Phys. A 36, 7751 (2003) | Óptica clásica | Modos láser de Lissajous en cavidades degeneradas | no | no | no |
| Zheng, Hsieh, Chen, "Quantifying the emergence of structured laser beams relevant to Lissajous parametric surfaces" | Óptica clásica | Cuantifica la aparición de modos de Lissajous frente a degeneraciones de frecuencia | no | parcial (análogo) | no |
| "Polygonal vortex beams in quasi-frequency-degenerate states", arXiv:1805.01697 | Óptica clásica | Haces en resonadores casi degenerados | parcial (análogo) | no | no |
| Arecchi et al., PRA 6, 2211 (1972) | Espín SU(2) | Precesión de Larmor de estados coherentes de espín | sí, solo 1:1 | no | no |
| Pezzè y Smerzi, arXiv:1411.5164 | Metrología | F_Q = N para estados coherentes de espín | no | no | parcial (cota) |
| Proppe et al., arXiv:2506.13488 (2025) | Método | CNN como estimador óptimo en el límite cuántico | no | no | parcial (método) |
| Lumino et al., arXiv:1712.07570 | Método | Estimación de fase con aprendizaje automático cerca de Cramér–Rao | no | no | parcial (método) |
| Moran y Hussin (2019); Moran, Hussin, Marquette (2:1); Doll e Ingold (2007); Makowski (2005) | Estados coherentes anisótropos | Construcciones estáticas o con razón exacta | no | no | no |

## Veredicto

- **G1 (precesión):** existe para p:q general. El caso 1:1 es precesión de Larmor (reproducción). Extensión: δ_ef = pδx − qδy y conservación de la familia.
- **G2 (tolerancia):** existe. Vecinos: cicatrices (eigenestados) y óptica láser clásica.
- **G3 (estimación):** existe como aplicación; el método (CNN cerca de Cramér–Rao) ya existe en otros sistemas.

**Global:** el gap existe en forma acotada.

> Los estados de Lissajous por proyección se han estudiado solo con razón de frecuencias exactamente conmensurable y como estados estacionarios [Russo 2024; Russo et al. 2026]. El caso casi conmensurable se ha abordado para estados propios perturbados [Keski-Rahkonen et al. 2019] y en análogos ópticos clásicos [grupo de Chen], pero no para la dinámica de estos estados ni para la cuantificación de su tolerancia o la estimación de la desafinación a partir de la figura.
