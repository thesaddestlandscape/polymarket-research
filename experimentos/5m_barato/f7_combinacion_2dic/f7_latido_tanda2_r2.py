#!/usr/bin/env python3
"""f7_latido_tanda2.py (2-Dic chief, Javi: «un mensaje por Telegram cada hora para saber si se ha caído»). Solo lectura.
Lee todos los run_manifest.json de f4/f7/tanda2/TOTAL/<fase>/*estado*, si el lanzador sigue vivo, carga, RAM y disco; manda 1 Telegram. --sin-telegram para probar."""
import glob, json, os, shutil, subprocess, sys, time
Z = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2'
def vivo(pidf):
    try: os.kill(int(open(pidf).read().strip()), 0); return True
    except Exception: return False
L = []; alarma = False
pidf = os.path.join(Z, 'TOTAL', 'lanza.pid')
viv = vivo(pidf); finbc = os.path.exists(os.path.join(Z, 'TOTAL', 'FIN_BC')); fin = os.path.exists(os.path.join(Z, 'TOTAL', 'FIN')) or finbc; fallo = os.path.exists(os.path.join(Z, 'TOTAL', 'FALLO'))
for m in sorted(glob.glob(Z + '/TOTAL/*/*estado*/run_manifest.json')):
    d = json.load(open(m)); c = d.get('cobertura', {}); fase = m.split('/')[-3] + '/' + m.split('/')[-2]
    edad = (time.time() - os.path.getmtime(m)) / 60
    L.append(f"{fase}: {d.get('estado')} {c.get('hechos',0)}/{c.get('esperados',0)} hechos, fallidos {c.get('fallidos',0)}, pend {c.get('pendientes',0)} (act. hace {edad:.0f} min)")
la = os.getloadavg()[1]; nc = os.cpu_count()
mem = int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1]) // 1024
disco = shutil.disk_usage('/mnt/HC_Volume_106538179').free / 1e9
if (not viv and not fin) or fallo: alarma = True
raiz = shutil.disk_usage('/').free / 1e9
if disco < 11 or raiz < 2: alarma = True
cab = ('🚨' if alarma else '🟢' if viv else '🏁') + f" F7 tanda2 COMPLETA {time.strftime('%d-%b %H:%MZ', time.gmtime())}: lanzador {'VIVO' if viv else ('FALLO: ' + open(os.path.join(Z,'TOTAL','FALLO')).read().strip() + ' (requiere chief)' if fallo else ('B/C terminado, post-FIN_BC sin relanzar' if finbc and not os.path.exists(os.path.join(Z, 'TOTAL', 'FIN')) else 'FIN') if fin else 'CAÍDO (el vigilante */15 lo relanza)')}"
txt = '\n'.join([cab] + (L or ['(sin manifiestos aún)']) + [f"load5/nproc {la/nc:.2f} | RAM libre {mem} MB | disco datos {disco:.1f} GB | disco sistema {raiz:.1f} GB"])
print(txt)
if '--sin-telegram' not in sys.argv:
    sys.path.insert(0, '/root/polymarket-research'); from shadow_digest import enviar_telegram; enviar_telegram(txt)
