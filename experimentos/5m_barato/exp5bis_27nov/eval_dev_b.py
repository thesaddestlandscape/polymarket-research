#!/usr/bin/env python3
"""eval_dev_b.py (30-Nov, engineer) -- evaluador de DESARROLLO del prereg B-DEC-K6V2-30NOV-v3 §3/§3bis (envoltorio de eval_prereg_b_k6v2.py; su sha va en FIRMAS antes de unir desenlaces).
Las 39 variantes (F y banda a posteriori; K6 v2 de la cadena), metricas §2, elegibilidad con RE (D-7 = B, sobre RS5), max-T acumulable por oleadas (mismos indices bootstrap) y ranking => dev_b_ranking.json.
Uso: python3 -I eval_dev_b.py --sims DIR --meta meta.json [--checks checks.json] --out dev_b_ranking.json   (rechaza dias >=29-N)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eval_prereg_b_k6v2 as E
if __name__ == '__main__':
    sys.exit(E.main_dev(sys.argv[1:]))
