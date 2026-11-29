"""tdist.py -- UNICA funcion de la t de Student para los IC90 bilaterales (cuantil 0,95) de exp5bis (ev_motor_29nov, btc_vs_eth_ack_29nov). Review 3 (imp 4):
scipy.stats.t.ppf(0.95, df) si scipy esta disponible; si no, tabla exacta hasta df 30 y 1,645 desde df 31 (la normal; error <= 3 % del IC en df 31, 0 % con scipy). df < 1 => ValueError (nunca un valor por defecto silencioso)."""
TABLA_T95 = {1: 6.314, 2: 2.920, 3: 2.353, 4: 2.132, 5: 2.015, 6: 1.943, 7: 1.895, 8: 1.860, 9: 1.833, 10: 1.812, 11: 1.796, 12: 1.782, 13: 1.771, 14: 1.761, 15: 1.753, 16: 1.746, 17: 1.740, 18: 1.734,
             19: 1.729, 20: 1.725, 21: 1.721, 22: 1.717, 23: 1.714, 24: 1.711, 25: 1.708, 26: 1.706, 27: 1.703, 28: 1.701, 29: 1.699, 30: 1.697}


def t95(df):
    df = int(df)
    if df < 1:
        raise ValueError(f'df={df} < 1')
    try:
        from scipy.stats import t as _t
        return float(_t.ppf(0.95, df))
    except ImportError:
        return TABLA_T95.get(df, 1.645)
