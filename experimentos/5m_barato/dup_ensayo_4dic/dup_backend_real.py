#!/usr/bin/env python3
"""dup_backend_real.py -- ADAPTADOR REAL del ensayo DUP (NO se importa en los tests ni en `--seco`). Capa FINA sobre codigo ya revisado del paquete de medicion de `l` (paquete_l/, vendor con sha256 verificado):
wallet DEDICADA (la de los ensayos B2/B3/B5 y P1b; ruta de credenciales y wallet FIJAS en vendor_main; falla si comparte credencial con produccion), firma V1/V2 POR MERCADO (selector gamma + /clob-markets),
GTD post-only, canal de usuario del CLOB (anclas `PLACEMENT`/`CANCELLATION` con hora de exchange y de recepcion) y saldo on-chain por 2 RPC.
Lo unico propio: la firma L2 de los DELETE de las piernas A/B (HMAC del mismo cliente, mismas cabeceras que ClientePropio) y el registro `cancel_try` de cada pierna en el canal de evidencia.
Solo envia con `python3 -I` y tras `dup_core.verificar_firma`. NUNCA cancel-all/cancel-market. NO lee .env aqui: el vendor abre SOLO `/root/.secrets/experimento_pares.env`."""
import os, sys, time, types, json

import dup_core as D
C = D.C
PL = D.PL_DIR + '/'
import pl_sender_real as R                                                    # noqa: E402  (importa pl_core; el paquete NO importa nada de dev ni de main)


class BackendReal:
    """Interfaz que consume dup_ensayo_real.Ensayo (y que el stub de los tests replica)."""
    real = True

    def __init__(self, cfg, evid_dir):
        self.cfg = cfg; self.evid_dir = evid_dir
        self.pcfg = C.Config()                                              # config del paquete: solo aporta wallet (cargar_env) y valida que es la dedicada
        if self.pcfg.wallet.lower() != cfg.wallet.lower():
            sys.exit('wallet del ensayo != wallet dedicada del paquete: NO envio')
        self.sender, self.env, self.reg = R.armar_envio(self.pcfg, evid_dir)      # fail-closed (sys.exit) si el vendor esta alterado, la wallet no es la dedicada o el canal de usuario no se adjunta
        self.mk = R.MercadosReal(coins=tuple(cfg.coins))
        self.cli = self.env.cli
        from py_clob_client_v2.http_helpers.helpers import _overload_headers      # del SDK VENDORIZADO (armar_envio ya lo cargo)
        self._overload = _overload_headers

    # ---- mercado y libro (solo lectura publica)
    def mercado(self, coin, lado_pref, ahora=time.time):
        """Mercado 5m de `coin` verificado por gamma + version de firma, con tiempo de sobra y libro que cumple la ficha (ask >= ask_min y bid >= bid_min en el token elegido). None si no hay."""
        cfg = self.cfg; mejor = None
        for slug, c, fin, toks, neg in self.mk.mercados(coin):
            if fin - ahora() < cfg.min_vida_mercado_s + cfg.prep_presupuesto_s + cfg.hold_max_s + 5.0:
                continue
            orden = (lado_pref, 1 - lado_pref)
            for lado in orden:
                tok = toks[lado]
                try:
                    t0 = time.monotonic(); bids, asks = self.mk.libro(tok); dt = time.monotonic() - t0
                except Exception:
                    continue
                if dt > cfg.libro_max_s or not bids or not asks:
                    continue
                if asks[0][0] >= cfg.ask_min and bids[0][0] >= cfg.bid_min and asks[0][0] >= cfg.precio + 0.02:
                    cand = dict(slug=slug, tok=tok, neg_risk=neg, fin=fin, lado=lado, mejor_bid=bids[0][0], mejor_ask=asks[0][0], libro_ms=round(dt * 1000, 1))
                    if mejor is None or cand['fin'] > mejor['fin']:
                        mejor = cand
                    break
        return mejor

    def libro(self, tok):
        t0 = time.monotonic(); bids, asks = self.mk.libro(tok)
        return bids, asks, time.monotonic() - t0

    # ---- altas (SDK compartido; las ALTAS no son lo que se mide)
    def preparar(self, tok):
        ok = self.sender.preparar(tok)
        try:
            self.ultimo_motivo_gate = None if ok else (getattr(self.reg, '_bloq', None) or {}).get('motivo')       # para el mensaje del A7
        except Exception:
            self.ultimo_motivo_gate = None
        return ok
    def colocar(self, tok, precio, size, clave, neg_risk, expira_s): return self.sender.colocar(tok, precio, size, clave, neg_risk=neg_risk, expira_s=expira_s)
    def enviar(self, handle): return self.sender.enviar(handle)
    def estado(self, oid): return self.sender.estado(oid)
    def abiertas_todas(self): return self.sender.abiertas_todas()
    def saldo(self): return self.sender.saldo()
    def chrony(self): return R.leer_chrony()
    def fills_push(self): return self.sender.fills_push()

    # ---- DELETE de las piernas
    def firmar_delete(self, ruta, cuerpo, serializado):
        """Cabeceras L2 (HMAC con el timestamp del momento) + las mismas `_overload_headers` que ClientePropio. Solo DELETE /order."""
        D.exigir(ruta == '/order', 'firmar_delete solo para DELETE /order')
        return self._overload('DELETE', self.cli._l2_headers('DELETE', ruta, body=cuerpo, serialized_body=serializado))

    def cancel_try(self, oid, t_pre_ms, t_resp_ms, resp, exc):
        """Deja la fila `cancel_try` de la pierna en el canal de evidencia (ancla `canceled` de plan_paquete_l.analiza)."""
        self.reg.cancel_try(types.SimpleNamespace(orderID=oid), t_pre_ms, t_resp_ms, resp if isinstance(resp, dict) else None, exc)

    def cancelar_individual(self, oid):
        """Ruta de recuperacion: DELETE /order por el cliente del SDK (un oid, jamas cancel-all). -> (resp|None, error|None)."""
        return self.env.cancelar_crudo(oid)

    def anclas_leer(self):
        try:
            self.reg.w.vaciar(timeout=5.0)
        except Exception:
            pass
        return C.leer_evid(os.path.join(self.evid_dir, 'cancel_evid_*.jsonl*'))

    def cerrar(self): self.sender.cerrar()


def _prohibido(*a, **k):
    raise AssertionError('MEDICION PREVIA: envio de ordenes PROHIBIDO (0 ordenes reales)')


class FirmadorReal:
    """SOLO para la medicion previa (a): carga el cliente de la wallet dedicada por el MISMO camino verificado (`cargar_env`: vendor por hash, SDK 1.2.2 vendorizado, credenciales != produccion) y expone UNICAMENTE la firma L2 de
    DELETE /order. Antes de nada se neutraliza todo camino de envio (`env.enviar`, `post_order`, `post_orders`, `create_and_post_*`): imposible un POST desde aqui. No abre canal de usuario, no lee saldo, no lista ordenes."""
    def __init__(self, cfg):
        pcfg = C.Config()
        if pcfg.wallet.lower() != cfg.wallet.lower():
            sys.exit('wallet del ensayo != wallet dedicada del paquete: NO ejecuto')
        self.env, _ce = R.cargar_env(pcfg)
        self.env.enviar = _prohibido
        for n in ('post_order', 'post_orders', 'create_and_post_order', 'create_and_post_market_order'):
            setattr(self.env.cli, n, _prohibido)
        self.cli = self.env.cli
        from py_clob_client_v2.http_helpers.helpers import _overload_headers
        self._overload = _overload_headers

    def firmar_delete(self, ruta, cuerpo, serializado):
        D.exigir(ruta == '/order', 'firmar_delete solo para DELETE /order')
        return self._overload('DELETE', self.cli._l2_headers('DELETE', ruta, body=cuerpo, serialized_body=serializado))
