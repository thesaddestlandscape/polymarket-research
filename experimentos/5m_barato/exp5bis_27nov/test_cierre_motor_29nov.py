"""Tests de dias_complete (cierre_motor_29nov) y del veredicto M4: COMPLETE por moneda, no por fecha. 0 red, 0 ordenes."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cierre_motor_29nov as C


def man(tmp, dia, estado='COMPLETE', ja=0.999, jb=0.999, frac=1.0):
    d = {'dia': dia, 'estado_cadena_v2v3': {'eth': {'estado': estado, 'join_prints_a_cadena': ja, 'join_cadena_a_prints': jb}}, 'por_moneda': {'eth': {'frac_mercados_tape': frac, 'filas_tape': 10}}}
    (tmp / f'cinta_manifest_{dia}.json').write_text(json.dumps(d))


def test_dias_complete_exige_estado_join_ambos_sentidos_y_mercados(tmp_path, monkeypatch):
    monkeypatch.setattr(C, 'CINTA', str(tmp_path) + '/')
    man(tmp_path, '2026-11-24'); man(tmp_path, '2026-11-25', estado='PARTIAL'); man(tmp_path, '2026-11-26', jb=0.94); man(tmp_path, '2026-11-27', ja=0.99, jb=0.96, frac=0.89); man(tmp_path, '2026-11-28', frac=0.90)
    r = C.dias_complete('eth')
    assert {d: v['ok'] for d, v in r.items()} == {'2026-11-24': True, '2026-11-25': False, '2026-11-26': False, '2026-11-27': False, '2026-11-28': True}
    assert C.dias_complete('sol') == {}            # moneda sin entrada en el manifest => excluida, nunca 0
