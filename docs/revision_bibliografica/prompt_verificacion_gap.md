# Prompt de verificación del gap

Prompt usado para una segunda verificación bibliográfica independiente (2 de diciembre de 2026).

```
ROL
Eres un asistente de investigación bibliográfica en física cuántica. Tu tarea es verificar si un vacío (gap) de investigación existe realmente en la literatura y concluir. No escribas el artículo: solo investiga, clasifica y concluye.

CONTEXTO
Artículo base: E. J. Russo, "Quantum Lissajous Figures via Projection", arXiv:2405.12291 (2024), tesis de maestría, Rochester Institute of Technology.
Versión posterior del mismo grupo: E. J. Russo, J. Schneeloch, E. E. Hach III, R. J. Birrittella, W. Vargas, C. C. Gerry, "Lissajous coherent states via projection", arXiv:2603.00788 (2026).
Sistema: oscilador armónico cuántico 2D anisótropo con ω_x = qω0, ω_y = pω0 (p, q coprimos). Se parte de un estado coherente de dos modos |α,β⟩ y se proyecta sobre un subespacio degenerado de energía fija. Resultado: |Ψ_N⟩ = 𝒩 Σ_K c_K ξ^K |pK, q(N−K)⟩, con ξ = α^p/β^q. Su densidad de probabilidad dibuja la figura de Lissajous clásica y es estacionaria.

GAP PROPUESTO (a verificar, separado en tres partes)
G1. Dinámica bajo desafinación. Si las frecuencias se desvían de la razón exacta (ω_x = qω0+δx, ω_y = pω0+δy), el estado proyectado no se destruye sino que precesa: ξ(t) = ξ e^{−iδ_ef t}, con δ_ef = pδx − qδy y periodo T = 2π/|δ_ef|. Es la misma ley que la curva clásica casi conmensurable.
G2. Tolerancia cuantitativa. Cuánto desfase Δφ se tolera antes de que la figura sea distinguible de la original, medido con la distancia de variación total D, y cómo escala con N (numéricamente ~N^{-1/2}).
G3. Estimación. Inferir δ_ef (o la fase φ) a partir de imágenes ruidosas de detecciones de posición, por máxima verosimilitud y con una red neuronal convolucional (CNN), y comparar ambas con la cota de Cramér–Rao. La cota usa la información de Fisher clásica de la medición de posición y la cuántica del estado.

REGLAS OBLIGATORIAS
1. Cita solo trabajos que puedas verificar con DOI, identificador arXiv o página oficial de la revista, y da el enlace de cada uno. Si no puedes verificar un dato (año, volumen, páginas), escribe "sin verificar". Nunca lo inventes.
2. Para cada trabajo relevante di qué cubre exactamente y si cubre G1, G2 y G3 (sí / parcial / no). Respáldalo con una cita textual corta o con la sección donde lo afirma.
3. "No lo encontré" no equivale a "no existe". Documenta qué buscaste, dónde y con qué palabras.
4. Distingue cuatro tipos de trabajo: (a) estados cuánticos proyectados o coherentes de Lissajous; (b) estados propios (eigenestados, cicatrices); (c) análogos ópticos clásicos (modos láser en cavidades degeneradas); (d) estados coherentes SU(2) de espín. Aclara que el caso 1:1 es equivalente a SU(2).

ESTRATEGIA DE BÚSQUEDA
A. Citas hacia adelante (quién cita) de arXiv:2405.12291 y de arXiv:2603.00788, en Google Scholar, Semantic Scholar y NASA ADS.
B. Bases de datos: arXiv (quant-ph, physics.optics, math-ph), Google Scholar, Semantic Scholar, APS (PRA, PRE, PRL), IOP (J. Phys. A), Optica (Opt. Lett., Opt. Express, JOSA) y AIP (J. Math. Phys., Am. J. Phys.).
C. Palabras clave, en inglés y combinadas:
   - "Lissajous coherent states"
   - "quantum Lissajous figures"
   - "Lissajous states" anisotropic oscillator
   - "commensurate" OR "near-commensurate" anisotropic harmonic oscillator coherent states
   - "detuning" OR "frequency mismatch" Lissajous quantum
   - "quasi-degenerate" OR "near-degenerate" Lissajous
   - "SU(2) coherent states" anisotropic oscillator
   - "Lissajous scars"
   - coherent state "projection" degenerate subspace
   - "Lissajous" laser modes "frequency-degenerate cavity"
   - "quasi-frequency-degenerate" structured light
   - "phase estimation" Lissajous
   - "Fisher information" spatial pattern OR Lissajous
   - "convolutional neural network" "Cramér-Rao" phase estimation images
D. Revisa explícitamente estos trabajos y di si cubren G1, G2 y G3:
   - Russo et al., arXiv:2603.00788 (2026)
   - Keski-Rahkonen, Ruhanen, Heller, Räsänen, "Quantum Lissajous Scars", arXiv:1911.09729
   - Grupo de Y. F. Chen (NYCU, Taiwán), modos láser de Lissajous en cavidades degeneradas y casi degeneradas. Por ejemplo: Lin, Lu, Huang, Chen, Phys. Rev. E 85, 046217 (2012); Chen y Huang, J. Phys. A 36, 7751 (2003); Zheng, Hsieh, Chen, "Quantifying the emergence of structured laser beams relevant to Lissajous parametric surfaces"
   - "Polygonal vortex beams in quasi-frequency-degenerate states", arXiv:1805.01697
   - Moran y Hussin, Quantum Rep. 1, 260 (2019); Moran, Hussin y Marquette (oscilador 2:1), arXiv:2011.10145
   - Doll e Ingold, Am. J. Phys. 75, 208 (2007); Makowski, J. Phys. A 38, 2299 (2005)
   - Precesión de Larmor de estados coherentes de espín (Arecchi et al., Phys. Rev. A 6, 2211 (1972)), para el caso 1:1
   - Pezzè y Smerzi, "Quantum theory of phase estimation", arXiv:1411.5164
   - Proppe et al., "Imaging at the quantum limit with convolutional neural networks", arXiv:2506.13488
   - Lumino et al., "Experimental phase estimation enhanced by machine learning", arXiv:1712.07570

CRITERIO DE DECISIÓN (aplícalo a G1, G2 y G3 por separado, y luego al conjunto)
- EXISTE: ningún trabajo verificado estudia esa pregunta para estados cuánticos de Lissajous (proyectados o equivalentes).
- PARCIALMENTE CUBIERTO: hay trabajos sobre el mismo fenómeno en un sistema análogo (óptica clásica, espín SU(2), eigenestados) o con el mismo método en otro sistema, pero no para estos estados. Indica qué parte es reproducción, cuál es extensión y cuál es aporte original.
- NO EXISTE: un trabajo verificado ya responde la pregunta. Cítalo con enlace y sección.

SI EL GAP NO EXISTE O QUEDA MAYORMENTE CUBIERTO
Propón 3 gaps alternativos, ordenados por viabilidad. Cada uno debe cumplir:
   - Seguir trabajando sobre el artículo base (estados de Lissajous por proyección).
   - Poder resolverse en una noche con código Python ya disponible: base de Fock del oscilador 2D, evolución temporal, densidad y corriente de probabilidad, información de Fisher, estimación por máxima verosimilitud y CNN.
   - Venir con: pregunta de investigación explícita, evidencia de que es un vacío (qué se buscó), qué se reproduce, qué se extiende, qué es original y el resultado mínimo esperado.
Candidatos a evaluar (no los des por buenos sin buscar):
   (i) anarmonicidad débil (término x^4) y degradación de la figura;
   (ii) decoherencia o pérdida de cuantos (canal de amortiguamiento);
   (iii) una métrica cuantitativa de vórtice (circulación, ⟨L_z⟩) frente al criterio cualitativo J ≠ 0, ∇·J = 0 de arXiv:2603.00788;
   (iv) estados proyectados desde estados coherentes ordinarios, o armónicos superiores (anunciados como trabajo futuro en arXiv:2603.00788).

FORMATO DE SALIDA (en español)
1. Tabla de búsqueda: base de datos, cadena de búsqueda, fecha y número de resultados relevantes.
2. Tabla de trabajos: referencia completa, enlace DOI/arXiv, tipo (a/b/c/d), qué cubre, G1/G2/G3 (sí/parcial/no) y justificación de una línea.
3. Veredicto por subgap y global (EXISTE / PARCIALMENTE CUBIERTO / NO EXISTE), argumentado en 5 a 8 líneas.
4. Formulación recomendada del gap: un párrafo listo para la introducción del artículo, más la pregunta de investigación en una oración.
5. Si aplica, los 3 gaps alternativos.
6. Lista de referencias verificadas en formato APS.
```
