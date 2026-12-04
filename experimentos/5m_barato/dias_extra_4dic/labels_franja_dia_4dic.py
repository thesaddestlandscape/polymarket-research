#!/usr/bin/env python3
"""labels_franja_dia_4dic.py DIA OUTDIR -- genera OUTDIR/labels_franja_DIA.json con la MISMA formula que f7_camplio_p2.labels_dia (clave = inicio de ventana 5m en epoch s; valor = not (13 <= hora UTC < 21)). Idempotente; si el fichero existe y difiere, falla. Imprime la ruta. Motivo: las celdas P2 de la plantilla (17-N) llevan F7_PW_LABELS=labels_franja_2026-11-17.json; en otro dia las etiquetas de franja serian de OTRO dia (bug detectado 4-Dic)."""
import sys, os, json, calendar, time
dia, d = sys.argv[1], sys.argv[2]; os.makedirs(d, exist_ok=True)
t0 = calendar.timegm(time.strptime(dia, '%Y-%m-%d')); txt = json.dumps({str(t): not (13 <= ((t % 86400) // 3600) < 21) for t in range(t0, t0 + 86400, 300)}, indent=1, sort_keys=True)
p = f'{d}/labels_franja_{dia}.json'
if os.path.exists(p):
    if open(p).read() != txt: sys.exit(f'{p} existe y difiere')
else:
    open(p + '.tmp', 'w').write(txt); os.replace(p + '.tmp', p)
print(p)
