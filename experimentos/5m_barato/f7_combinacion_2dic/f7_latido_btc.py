#!/usr/bin/env python3
"""f7_latido_btc.py (engineer 2-Dic noche; F7-BTC ENMIENDA A4; molde f7_latido_tanda2.py) -- latido horario por Telegram de la tanda BTC: fase (espera FIN_BC / PASO 0 / T0 TS T1 T2 T3 T4), hechos/esperados, SR1, lanzador vivo, carga/RAM/disco. Solo lectura. --sin-telegram para probar."""
import glob, json, os, shutil, sys, time
R = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7btc'; T = R + '/tanda'; P = R + '/paso0'
FIN_BC = '/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7/tanda2/TOTAL/FIN_BC'
def vivo(pidf):
    try: os.kill(int(open(pidf).read().strip()), 0); return True
    except Exception: return False
def rd(p, d=''):
    try: return open(p).read().strip()
    except Exception: return d
L = []; alarma = False
viv = vivo(T + '/lanza.pid'); fin = os.path.exists(T + '/FIN'); fallo = os.path.exists(T + '/FALLO'); bloq = os.path.exists(T + '/BLOCKED')
if not os.path.exists(FIN_BC): L.append('fase: esperando FIN_BC de B (BTC va detras)')
for f in ('COMPLETE', 'PARTIAL', 'BLOCKED', 'FALLO'):
    if os.path.exists(f'{P}/{f}'): L.append(f'PASO 0: {f} ' + (rd(f'{P}/{f}')[:160] if f != 'COMPLETE' else '')); break
else:
    if os.path.exists(P + '/lanza_paso0.log'): L.append('PASO 0: en curso / ultima linea: ' + rd(P + '/lanza_paso0.log').splitlines()[-1][:140])
for m in sorted(glob.glob(T + '/estado_*/run_manifest.json')):
    d = json.load(open(m)); c = d.get('cobertura', {}); fase = m.split('/')[-2].replace('estado_', '')
    L.append(f"{fase}: {d.get('estado')} {c.get('hechos',0)}/{c.get('esperados',0)} hechos, fallidos {c.get('fallidos',0)}, pend {c.get('pendientes',0)} (act. hace {(time.time()-os.path.getmtime(m))/60:.0f} min)")
sr = rd(T + '/STOPRULE.json')
if sr:
    d = json.loads(sr); L.append(f"SR1 (solo informativa, no poda): {d.get('decision')} {d.get('motivos')}")
la = os.getloadavg()[1]; nc = os.cpu_count(); mem = int([l for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0].split()[1]) // 1024
disco = shutil.disk_usage('/mnt/HC_Volume_106538179').free / 1e9; raiz = shutil.disk_usage('/').free / 1e9
stop = os.path.exists(T + '/STOP')   # 4-Dic: pausa deliberada (Javi) != caido; sin alarma ni 'el vigilante lo relanza' (el vigilante sale con STOP)
if (not viv and not fin and not stop) or fallo or bloq or disco < 12 or raiz < 2: alarma = True
estado = 'FIN' if fin else 'VIVO' if viv else ('FALLO: ' + rd(T + '/FALLO') + ' (requiere chief)') if fallo else ('BLOCKED: ' + rd(T + '/BLOCKED')[:120]) if bloq else ('PAUSADO (STOP: ' + rd(T + '/STOP')[:90] + ')') if stop else 'CAIDO (el vigilante */15 lo relanza)'
txt = '\n'.join([('🚨' if alarma else '🏁' if fin else '⏸️' if stop else '🟢') + f" F7-BTC {time.strftime('%d-%b %H:%MZ', time.gmtime())}: lanzador {estado}"] + (L or ['(sin manifiestos aun)']) + [f"load5/nproc {la/nc:.2f} | RAM libre {mem} MB | disco datos {disco:.1f} GB | disco sistema {raiz:.1f} GB"])
print(txt)
if '--sin-telegram' not in sys.argv:
    sys.path.insert(0, '/root/polymarket-research'); from shadow_digest import enviar_telegram; enviar_telegram(txt)
