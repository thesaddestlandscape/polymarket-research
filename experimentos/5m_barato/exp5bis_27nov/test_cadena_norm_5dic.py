#!/usr/bin/env python3
"""5-Dic: tests de cadena_norm (fixture V1+V3 en tmp, sin tocar datalogs). python3 -I -B test_cadena_norm_5dic.py"""
import os, sys, gzip, tempfile
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadena_v2v3 as CV
import cadena_norm as CN

H = 'tipo,bloque,ts_est,tx,log_index,order_hash,maker,taker,side,token_id,maker_amt,taker_amt,fee\n'


def w(p, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with gzip.open(p, 'wt') as f: f.write(H + ''.join(rows))


def main():
    old = (CV.BASE, CV.V2_DIRS, CV.V3_DIRS, CV.V3_CKPT, CN.KEEP_V1)
    with tempfile.TemporaryDirectory() as t:
        b = t + '/'
        CV.BASE = b; CV.V2_DIRS = (b,); CV.V3_DIRS = (b,); CN.KEEP_V1 = (b + 'keep_onchain_re_as_b/',)
        # dia V1+V3 (>=2-Dic): taker V3 -> EX_V1
        w(b + 'onchain_fills_2026-12-04.csv.gz', [f'F,1,100.0,0xa,1,h1,0xm1,{CN.EX_V1},0,111,5.0,5.0,0.0\n', 'F,1,100.0,0xa,2,h2,0xm2,0xtomador,1,111,5.0,5.0,0.0\n'])
        w(b + 'onchain_fills_v3_2026-12-04.csv.gz', [f'F,2,101.0,0xb,1,h3,0xm3,{CN.EX_V3.upper().replace("0X", "0x")},0,222,4.0,5.0,0.0\n', 'M,2,101.0,0xb,2,h4,0xm4,0xotro,0,222,4.0,5.0,0.0\n'])
        r = CN.rutas('2026-12-04'); assert [v for v, _ in r] == ['v2', 'v3'], r
        df = CN.leer('2026-12-04', usecols=['tipo', 'tx', 'maker', 'taker', 'side', 'token_id'], con_ver=True)
        assert len(df) == 4 and isinstance(df.token_id.iloc[0], str)
        assert (df[df.ver == 'v3'].taker.iloc[0] == CN.EX_V1) and (df[df.ver == 'v3'].taker.iloc[1] == '0xotro'), df
        assert (df.taker == CN.EX_V1).sum() == 2 and (df.taker == '0xtomador').sum() == 1          # V1 intacto, ajeno intacto
        f = CN.leer('2026-12-04', usecols=['tipo', 'tx', 'taker'], filtro=lambda c: c[(c.tipo == 'F') & (c.taker != CN.EX_V1)])
        assert list(f.taker) == ['0xtomador'], f
        # dia >= 23-Nov sin V3 -> fail loud
        w(b + 'onchain_fills_2026-12-03.csv.gz', ['F,1,1.0,0xa,1,h1,0xm1,0xe,0,1,1.0,1.0,0.0\n'])
        try: CN.rutas('2026-12-03'); raise SystemExit('FALLO: debia FileNotFoundError (V3 obligatoria)')
        except FileNotFoundError: pass
        # dia antiguo: fallback a keep_ ; _parcial ignorado ; V1 identica antes/despues (sin tocar nada)
        w(b + 'keep_onchain_re_as_b/onchain_fills_2026-11-10.csv.gz', [f'F,1,1.0,0xa,1,h1,0xm1,{CN.EX_V1},0,1,1.0,1.0,0.0\n'])
        w(b + 'keep_onchain_re_as_b/onchain_fills_2026-11-10_parcial.csv.gz', ['F,1,1.0,0xz,1,h1,0xm1,0xe,0,1,1.0,1.0,0.0\n'])
        r = CN.rutas('2026-11-10'); assert len(r) == 1 and r[0][1].endswith('keep_onchain_re_as_b/onchain_fills_2026-11-10.csv.gz'), r
        d = CN.leer('2026-11-10'); assert len(d) == 1 and d.taker.iloc[0] == CN.EX_V1
        # dia sin nada -> fail loud
        try: CN.rutas('2026-11-11'); raise SystemExit('FALLO: debia FileNotFoundError')
        except FileNotFoundError: pass
        # dia vacio de filas -> DataFrame vacio con columnas
        w(b + 'onchain_fills_2026-12-06.csv.gz', []); w(b + 'onchain_fills_v3_2026-12-06.csv.gz', [])
        e = CN.leer('2026-12-06', usecols=['tipo', 'taker']); assert len(e) == 0
        # base=DIR y estricto=False (sonda1/reprocesos): solo ese dir; dia+1 incompleto no bloquea
        with tempfile.TemporaryDirectory() as t2:
            w(t2 + '/onchain_fills_2026-12-04.csv.gz', ['F,1,1.0,0xa,1,h,0xm,0xt,0,1,1,1,0\n'])
            try: CN.rutas('2026-12-04', base=t2); raise SystemExit('FALLO: V3 obligatoria con base')
            except FileNotFoundError: pass
            assert [v for v, _ in CN.rutas('2026-12-04', base=t2, estricto=False)] == ['v2']
            assert CN.rutas('2026-12-05', base=t2, estricto=False) == []
            w(t2 + '/onchain_fills_v3_2026-12-04.csv.gz', ['F,2,1.0,0xb,1,h,0xm,0xt,0,2,1,1,0\n']); assert [v for v, _ in CN.rutas('2026-12-04', base=t2)] == ['v2', 'v3']
            w(t2 + '/onchain_fills_v3_2026-12-07.csv.gz', [])      # ronda 5: V1 SIEMPRE obligatoria (la version no se fija por fecha): falta V1 = FileNotFoundError, tambien tras el 3-Dic
            try: CN.rutas('2026-12-07', base=t2); raise SystemExit('FALLO: dia >= 3-Dic sin V1 debia ser FileNotFoundError')
            except FileNotFoundError: pass
            assert [v for v, _ in CN.rutas('2026-12-07', base=t2, estricto=False)] == ['v3']
            assert CN.v1_requerida('2026-12-02') and CN.v1_requerida('2026-12-03') and CN.v1_requerida('2026-12-30')
    CV.BASE, CV.V2_DIRS, CV.V3_DIRS, CV.V3_CKPT, CN.KEEP_V1 = old
    # criterio unico de x_D (>=1000 filas): vacio (20 bytes), corto, corrupto, inexistente -> False; suficiente -> True
    with tempfile.TemporaryDirectory() as t3:
        def wx(name, n):
            with gzip.open(t3 + '/' + name, 'wt') as f: f.write(''.join('x,%d\n' % i for i in range(n)))
        wx('vacio.gz', 0); wx('corto.gz', 999); wx('ok.gz', 1000)
        open(t3 + '/corrupto.gz', 'wb').write(b'no es gzip')
        import zlib
        raw = gzip.compress(''.join('x,%d,%s\n' % (i, 'abcdefghij' * 10) for i in range(5000)).encode())
        open(t3 + '/trunc.gz', 'wb').write(raw[:len(raw) // 2])      # truncado -> EOFError
        bad = bytearray(raw); bad[30:50] = b'\xff' * 20; open(t3 + '/dano.gz', 'wb').write(bytes(bad))      # deflate dañado al inicio -> zlib.error
        bad = bytearray(raw); bad[len(raw) // 3:len(raw) // 3 + 20] = b'\xff' * 20; open(t3 + '/dano_crc.gz', 'wb').write(bytes(bad))      # dañado a mitad -> BadGzipFile (OSError)
        for nm in ('trunc.gz', 'dano.gz', 'dano_crc.gz'): assert not CN.x_con_filas(t3 + '/' + nm, n=5000), nm
        try:
            with gzip.open(t3 + '/dano.gz', 'rb') as _f: _f.read()
            raise SystemExit('FALLO: dano.gz no estaba dañado')
        except zlib.error: pass      # confirma que ESTE caso ejerce la rama zlib.error
        assert not CN.x_con_filas(t3 + '/vacio.gz') and not CN.x_con_filas(t3 + '/corto.gz') and not CN.x_con_filas(t3 + '/corrupto.gz') and not CN.x_con_filas(t3 + '/no_existe.gz')
        assert CN.x_con_filas(t3 + '/ok.gz')
    # evidencia V1+V3 (sidecar unico): valida, caduca si cambia el tamano, exige V1 y V3, fail-closed ante sidecar corrupto
    with tempfile.TemporaryDirectory() as t4:
        dst = t4 + '/m5_onchain_2026-12-04.csv.gz'
        with gzip.open(dst, 'wt') as f: f.write('x\n')
        assert not CN.evidencia_v1v3(dst)                                           # sin sidecar
        CN.escribe_evidencia(dst, [t4 + '/onchain_fills_2026-12-04.csv.gz', t4 + '/onchain_fills_v3_2026-12-04.csv.gz'], marco='5min', n_out=1)
        assert CN.ruta_evidencia(dst).endswith('m5_onchain_2026-12-04.fuentes.json') and CN.evidencia_v1v3(dst)
        with gzip.open(dst, 'wt') as f: f.write('x\ny\nz\n' * 50)
        assert not CN.evidencia_v1v3(dst)                                           # fichero reescrito por otro: caduca
        CN.escribe_evidencia(dst, [t4 + '/onchain_fills_2026-12-04.csv.gz'], marco='5min'); assert not CN.evidencia_v1v3(dst)      # solo V1
        CN.escribe_evidencia(dst, [t4 + '/onchain_fills_v3_2026-12-04.csv.gz'], marco='5min'); assert not CN.evidencia_v1v3(dst)   # solo V3
        with gzip.open(dst, 'wt') as f: f.write('x\n')
        n0 = os.stat(dst).st_size; CN.borra_evidencia(dst)
        assert CN.escribe_evidencia(dst, [t4 + '/onchain_fills_2026-12-04.csv.gz', t4 + '/onchain_fills_v3_2026-12-04.csv.gz'], marco='5min', bytes_validados=n0 + 1) is False and not os.path.exists(CN.ruta_evidencia(dst))   # disco != validado: no escribe
        assert CN.escribe_evidencia(dst, [t4 + '/onchain_fills_2026-12-04.csv.gz', t4 + '/onchain_fills_v3_2026-12-04.csv.gz'], marco='5min', bytes_validados=n0) is True and CN.evidencia_v1v3(dst)
        open(CN.ruta_evidencia(dst), 'w').write('{no json'); assert not CN.evidencia_v1v3(dst)
        CN.borra_evidencia(dst); CN.borra_evidencia(dst); assert not os.path.exists(CN.ruta_evidencia(dst))
    print('OK test_cadena_norm_5dic')


main()
