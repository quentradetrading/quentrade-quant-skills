"""Backtest bar demi bar yang konservatif, satu posisi, notional tetap 1x ekuitas.

bars   : list dict {open, high, low, close}
signal : fungsi(bars_sampai_sekarang) -> None atau {"side": 1|-1, "stop": frac, "target": frac, "max_bars": int}
Sinyal dibaca pada close bar i, diisi di open bar i+1. Bila stop dan target
kena di bar yang sama, stop dianggap lebih dulu. Funding dan likuidasi TIDAK dimodelkan.
"""


def run(bars, signal, fee=0.0005, slippage=0.0002):
    trades, pos, pending = [], None, None
    for i, bar in enumerate(bars):
        if pending and pos is None:
            side = pending["side"]
            entry = bar["open"] * (1 + side * slippage)
            pos = dict(pending, entry=entry, bars=0, i=i)
            pending = None
        if pos:
            side, entry = pos["side"], pos["entry"]
            stop = entry * (1 - side * pos["stop"])
            target = entry * (1 + side * pos["target"])
            pos["bars"] += 1
            exit_px = why = None
            if (bar["low"] <= stop) if side == 1 else (bar["high"] >= stop):
                # gap melewati stop: isi di open, bukan di harga stop
                exit_px = min(stop, bar["open"]) if side == 1 else max(stop, bar["open"])
                why = "stop"
            elif (bar["high"] >= target) if side == 1 else (bar["low"] <= target):
                exit_px, why = target, "target"
            elif pos["bars"] >= pos.get("max_bars", 10 ** 9) or i == len(bars) - 1:
                exit_px, why = bar["close"], "time" if i < len(bars) - 1 else "end"
            if why:
                exit_px *= 1 - side * slippage
                gross = side * (exit_px - entry) / entry
                net = gross - fee - fee * exit_px / entry
                trades.append({"entry_i": pos["i"], "exit_i": i, "side": side, "ret": net, "why": why})
                pos = None
        if pos is None and i < len(bars) - 1:
            pending = signal(bars[: i + 1])
    return trades


def walk_forward(n, train, test, embargo=0):
    """Hasilkan (range_train, range_test) berurutan dengan jeda embargo."""
    if min(train, test) <= 0 or embargo < 0:
        raise ValueError("train/test harus > 0 dan embargo >= 0")
    start = 0
    while start + train + embargo + test <= n:
        first = start + train + embargo
        yield range(start, start + train), range(first, first + test)
        start += test
