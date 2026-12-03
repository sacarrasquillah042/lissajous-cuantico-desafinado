"""Figuras de Lissajous cuánticas en un oscilador desafinado."""
from .nucleo import (Lissajous, base_oa, dbase_oa, coef_lissajous, curva_clasica,
                     energias, delta_ef, evolucionar, fase_predicha, fidelidad)
from .metricas import tv, tolerancia_fase, fisher_pos, fisher_cuantica

__version__ = "0.1.0"
