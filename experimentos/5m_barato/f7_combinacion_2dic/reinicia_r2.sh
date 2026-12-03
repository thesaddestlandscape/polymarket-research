#!/bin/bash
# reinicia_r2.sh (engineer 3-Dic, ronda 3). Relevo del lanzador SIN perder ninguna dia-sim: STOP limpio (el orq acaba el dia-sim en curso, NO lo mata) y, cuando el viejo sale, lanza lanza_total_v2_r2.sh.
# Por ruta + PID guardado:  setsid nohup bash <este fichero> >/dev/null 2>&1 < /dev/null &   (PID en $W/reinicia.pid). Nunca pkill -f.  rc: 0 ok | 1,2 sin lanzador valido | 3 demasiado tarde (FIN_BC/FIN, antes o durante la espera) | 4 ya hay un reinicia | 5 ya relevado | 6 timeout (STOP deshecho) | 7 sello ENMIENDA2 no coincide | 8 ya habia un STOP | 9 el viejo dejo FALLO (r2 no se lanza)
set -u
Z=${F7_Z:-/root/polymarket-research-datalogs/exp5bis_27nov/paso3/frecuencia_30nov/f4/f7}; W=$Z/tanda2/TOTAL
F7C=${F7_F7C:-/root/polymarket-research/experimentos/5m_barato/f7_combinacion_2dic}; NUEVO=${F7_NUEVO:-lanza_total_v2_r2.sh}; ESPERA_MAX=${F7_REINICIA_MAX_S:-7200}
L=$W/lanza_total.log; ts(){ date -u +%FT%TZ; }; ns(){ date +%s.%N; }
exec 9>$W/reinicia.lock; flock -n 9 || { echo "$(ts) reinicia_r2: otra instancia en curso; salgo" >> $L; exit 4; }     # (hallazgo 4) instancia unica
echo $$ > $W/reinicia.pid
(cd $F7C && python3 -I -B f7_enmienda2_sello.py verifica) >> $L 2>&1 || { echo "$(ts) reinicia_r2: ENMIENDA2 no coincide; NO toco el lanzador viejo" >> $L; exit 7; }   # (6) antes de parar nada
P=$(cat $W/lanza.pid 2>/dev/null) || exit 1
[ -r /proc/$P/cmdline ] || { echo "$(ts) reinicia_r2: lanza.pid=$P no vive; aborto" >> $L; exit 2; }
C=$(tr '\0' ' ' < /proc/$P/cmdline) || { echo "$(ts) reinicia_r2: lanza.pid=$P no vive; aborto" >> $L; exit 2; }
echo "$C" | grep -q lanza_total_v2 || { echo "$(ts) reinicia_r2: lanza.pid=$P no es un lanza_total_v2*; aborto" >> $L; exit 2; }
echo "$C" | grep -q lanza_total_v2_r2 && { echo "$(ts) reinicia_r2: el lanzador ya es r2; nada que relevar" >> $L; exit 5; }
{ [ -f $W/FIN_BC ] || [ -f $W/FIN ]; } && { echo "$(ts) reinicia_r2: FIN_BC/FIN ya existe: demasiado tarde para el relevo (el viejo sigue)" >> $L; exit 3; }
STOPS="$W/B/estado/STOP $W/B/estado_r2/STOP $W/C/estado/STOP $W/C/conj_estado/STOP $W/STOP"
for s in $STOPS; do [ -e $s ] && { echo "$(ts) reinicia_r2: ya existe $s (STOP del chief u otro): rehuso sin tocar nada (rc 8)" >> $L; exit 8; }; done   # (N6)
echo "$(ts) reinicia_r2: STOP limpio de $P (acaba el dia-sim en curso; STOP en todos los estados de B y C)" >> $L
# (7) STOP en TODOS los estados que el lanzador viejo puede orquestar a continuacion (B, B pend, C, CONJ); parado() lo ve tras cada orq. Si el lanzador esta ya en B1/C el STOP actua en su proximo orq.
for s in $STOPS; do mkdir -p $(dirname $s); touch $s; done
T0=$(date +%s)
while kill -0 $P 2>/dev/null; do
  [ $(( $(date +%s) - T0 )) -ge $ESPERA_MAX ] && { rm -f $STOPS; echo "$(ts) reinicia_r2: el viejo no salio en ${ESPERA_MAX}s: STOP DESHECHO, el viejo sigue (rc 6)" >> $L; exit 6; }
  sleep 0.2
done
T1=$(ns); rm -f $STOPS      # solo los STOP que acabamos de crear (N6: si hubiera habido otros ya habriamos rehusado)
{ [ -f $W/FIN_BC ] || [ -f $W/FIN ]; } && { echo "$(ts) reinicia_r2: durante la espera aparecio FIN_BC/FIN: NO lanzo r2 (rc 3)" >> $L; exit 3; }   # (I3)
[ -f $W/FALLO ] && { echo "$(ts) reinicia_r2: el viejo salio con FALLO ($(head -c 120 $W/FALLO)): NO lanzo r2 ni toco FALLO (rc 9)" >> $L; exit 9; }   # (R5-I1)
{ cd $F7C && setsid nohup bash $F7C/$NUEVO >> $W/lanza_total.out 2>&1 < /dev/null; } 9>&- &   # fd 9 (flock) cerrado para TODO el grupo: el lanzador nuevo no hereda el cerrojo
echo "$(ts) reinicia_r2: viejo parado, relevo $NUEVO lanzado (hueco de relevo = $(echo "$(ns) - $T1" | bc) s hasta el fork)" >> $L
