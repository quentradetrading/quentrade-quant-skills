"""Uji statistik hasil backtest dari CSV berkolom 'ret' (return bersih per trade, 0.01 = 1%).

python validate.py trades.csv --trials 50 [--extra-cost-bps 5] [--sr-std 0.1]
Return dianggap dikompound berurutan dengan seluruh ekuitas.
"""
import argparse
import csv
import json
import math
import random
from statistics import NormalDist

N = NormalDist()
EULER = 0.5772156649015329


def moments(r):
    n = len(r)
    mean = sum(r) / n
    m2, m3, m4 = (sum((x - mean) ** k for x in r) / n for k in (2, 3, 4))
    if m2 <= 1e-18:
        raise ValueError("return tidak bervariasi")
    return mean, mean / math.sqrt(m2 * n / (n - 1)), m3 / m2 ** 1.5, m4 / m2 ** 2


def psr(r, benchmark=0.0):
    """Probabilistic Sharpe Ratio (Bailey & Lopez de Prado), Sharpe per trade."""
    _, sr, skew, kurt = moments(r)
    var = 1 - skew * sr + (kurt - 1) / 4 * sr ** 2
    if var <= 0:
        return None
    return N.cdf((sr - benchmark) * math.sqrt(len(r) - 1) / math.sqrt(var))


def expected_max_sharpe(trials, sr_std):
    if trials < 2:
        return 0.0
    return sr_std * ((1 - EULER) * N.inv_cdf(1 - 1 / trials)
                     + EULER * N.inv_cdf(1 - 1 / (trials * math.e)))


def max_drawdown(r):
    equity = peak = 1.0
    worst = 0.0
    for x in r:
        equity *= max(0.0, 1 + x)
        peak = max(peak, equity)
        worst = max(worst, 1 - equity / peak)
    return worst


def bootstrap_mdd(r, sims=2000, block=5, seed=7):
    rng = random.Random(seed)
    n = len(r)
    out = []
    for _ in range(sims):
        path = []
        while len(path) < n:
            s = rng.randrange(n)
            path.extend(r[(s + k) % n] for k in range(block))
        out.append(max_drawdown(path[:n]))
    out.sort()
    return out[int(0.5 * (sims - 1))], out[int(0.95 * (sims - 1))]


def report(r, trials=1, extra_cost_bps=0.0, sr_std=None):
    if len(r) < 3:
        raise ValueError("minimal 3 trade")
    r = [x - extra_cost_bps / 10_000 for x in r]
    mean, sr, skew, kurt = moments(r)
    wins = sum(x for x in r if x > 0)
    losses = -sum(x for x in r if x < 0)
    assumed = sr_std is None
    sr_std = 1 / math.sqrt(len(r) - 1) if assumed else sr_std
    med, p95 = bootstrap_mdd(r)
    out = {
        "trades": len(r),
        "winrate": sum(x > 0 for x in r) / len(r),
        "expectancy": mean,
        "profit_factor": wins / losses if losses else None,
        "total_return": math.prod(1 + x for x in r) - 1,
        "max_drawdown": max_drawdown(r),
        "bootstrap_mdd_median": med,
        "bootstrap_mdd_p95": p95,
        "sharpe_per_trade": sr,
        "skew": skew,
        "kurtosis": kurt,
        "psr_vs_zero": psr(r),
        "deflated_sharpe": psr(r, expected_max_sharpe(trials, sr_std)),
        "trials": trials,
        "sr_std_is_assumption": assumed,
        "warnings": [],
    }
    if len(r) < 100:
        out["warnings"].append("kurang dari 100 trade: bukti lemah")
    if trials == 1:
        out["warnings"].append("trials=1: isi jumlah percobaan sebenarnya")
    if mean <= 0:
        out["warnings"].append("ekspektasi bersih tidak positif: tolak")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--trials", type=int, default=1)
    ap.add_argument("--extra-cost-bps", type=float, default=0.0)
    ap.add_argument("--sr-std", type=float)
    a = ap.parse_args()
    with open(a.csv, newline="") as f:
        rets = [float(row["ret"]) for row in csv.DictReader(f)]
    print(json.dumps(report(rets, a.trials, a.extra_cost_bps, a.sr_std), indent=2))
