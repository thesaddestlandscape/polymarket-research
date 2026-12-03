#!/usr/bin/env python3
"""f7_enmienda2_sello.py [sella|verifica] (engineer 3-Dic, ronda 3) -- sello de la ENMIENDA2 (relevo r2): sha256 de lanza_total_v2_r2.sh, reinicia_r2.sh, lanza_paso4_r2.sh, f7_vigilante_r2.sh,
f7_latido_tanda2_r2.py y de la propia enmienda (md), mas CONTROL de que no cambian f7_orq_v2.py, f7_ventana.py, f7_bc.py, lanza_total_v2.sh. NO toca REGLA_BC_SELLADA/ENMIENDA1 ni finalistas/calibracion/seleccion.
`verifica` rc 0/3 (fail-closed). Lo ejecutan al arrancar: lanza_total_v2_r2.sh, reinicia_r2.sh (antes de parar nada), lanza_paso4_r2.sh y f7_vigilante_r2.sh (antes de relanzar). Hooks F7_ENM2_JSON/F7_ENM2_MD solo para pruebas."""
import hashlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/'
JS = os.environ.get('F7_ENM2_JSON', Z + 'REGLA_ENMIENDA2_r2_3dic.json')
SRC = os.environ.get('F7_ENM2_SRC', AQUI + '/PROPUESTA_ENMIENDA2_prio_3dic_BORRADOR.md')   # borrador editable; el sello cubre su COPIA CONGELADA (chmod 444) en MD
MD = os.environ.get('F7_ENM2_MD', Z + 'ENMIENDA2_r2_3dic.md')
CODIGO = ('lanza_total_v2_r2.sh', 'reinicia_r2.sh', 'lanza_paso4_r2.sh', 'f7_vigilante_r2.sh', 'f7_latido_tanda2_r2.py')
CONTROL = ('f7_orq_v2.py', 'f7_ventana.py', 'f7_bc.py', 'lanza_total_v2.sh')
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def sella(force=False):
    if os.path.exists(JS) and not force: raise SystemExit('ya existe el sello (usa --force con motivo)')
    import shutil
    if os.path.exists(MD): os.chmod(MD, 0o644)
    shutil.copyfile(SRC, MD); os.chmod(MD, 0o444)
    d = dict(tipo='ENMIENDA2_r2_3dic', firma='Javi 3-Dic (chat): que los agentes decidan lo optimo siempre que no cambie finalistas, calibracion ni seleccion',
             codigo={n: sha(os.path.join(AQUI, n)) for n in CODIGO}, control_no_cambian={n: sha(os.path.join(AQUI, n)) for n in CONTROL}, enmienda_md=sha(MD))
    tmp = JS + '.tmp'; json.dump(d, open(tmp, 'w'), indent=1); os.replace(tmp, JS); open(JS + '.sha256', 'w').write(sha(JS) + '  ' + os.path.basename(JS) + '\n'); return d
def verifica():
    try:
        if open(JS + '.sha256').read().split()[0] != sha(JS): return False, 'JSON ENMIENDA2 cambiado tras sellarse'
        d = json.load(open(JS))
        for k in ('codigo', 'control_no_cambian'):
            for n, h in d[k].items():
                if sha(os.path.join(AQUI, n)) != h: return False, f'{k}: {n} cambio tras el sello'
        if sha(MD) != d['enmienda_md']: return False, 'texto de la enmienda cambio'
    except Exception as e:
        return False, f'{type(e).__name__}: {e}'
    return True, 'ENMIENDA2 sello OK'
if __name__ == '__main__':
    a = sys.argv[1:] or ['verifica']
    if a[0] == 'sella': print(json.dumps(sella('--force' in a), indent=1)[:200]); sys.exit(0)
    ok, m = verifica(); print(m); sys.exit(0 if ok else 3)
