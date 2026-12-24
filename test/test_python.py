import pathlib
import sys

root = pathlib.Path(__file__).resolve().parents[1] / "packages"
sys.path.insert(0, str(root / "quentrade-quant-python/skill/scripts"))
sys.path.insert(0, str(root / "quentrade-quant-backtesting/skill/scripts"))
sys.dont_write_bytecode = True

import engine
import validate
from orderflow import book_imbalance, microprice, ofi_step, volume_delta, zscore
from quentrade_client import QuentradeClient, build_payload


def raises(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


assert volume_delta([(2, True), (1, False)]) == {"delta": 1, "total": 3, "ratio": 1 / 3}
assert book_imbalance([(99, 3)], [(101, 1)]) == 0.5
assert microprice([(99, 3)], [(101, 1)]) == 100.5
assert ofi_step((99, 1, 101, 1), (99, 3, 101, 1)) == 2
assert zscore([1, 2, 3], 4) == 2.0

p = build_payload("entry_long", "BTC/USDT", "futures", 10, leverage=3)
assert p["quote_amount"] == 10 and "price" not in p and "secret" not in p
assert "quote_amount" not in build_payload("exit_long", "BTC/USDT", "spot")
assert raises(lambda: build_payload("entry_short", "BTC/USDT", "spot", 10))
assert raises(lambda: build_payload("entry_long", "BTC/USDT", "spot", 0))
assert raises(lambda: build_payload("entry_long", "BTC/USDT", "spot", float("nan")))
assert raises(lambda: build_payload("entry_long", "BTC/USDT", "spot", 10, "limit"))
c = QuentradeClient(live=False)
assert c.send("a", p)["status"] == "dry_run"
assert c.send("a", p)["status"] == "duplicate_skipped"

bar = lambda o, h, l, cl: {"open": o, "high": h, "low": l, "close": cl}
once = lambda b: {"side": 1, "stop": 0.01, "target": 0.02} if len(b) == 1 else None
both = engine.run([bar(100, 100, 100, 100), bar(100, 103, 98, 100)], once, 0, 0)
assert both[0]["why"] == "stop" and abs(both[0]["ret"] + 0.01) < 1e-12
gap = engine.run([bar(100, 100, 100, 100), bar(100, 101, 99.5, 100), bar(95, 96, 94, 95)], once, 0, 0)
assert abs(gap[0]["ret"] + 0.05) < 1e-12
assert all(set(a).isdisjoint(b) and b.start == a.stop + 2 for a, b in engine.walk_forward(100, 40, 20, 2))

rets = [0.012, -0.008, 0.01, -0.009, 0.011, -0.007] * 30
one, many = validate.report(rets, 1), validate.report(rets, 500)
assert many["deflated_sharpe"] < one["deflated_sharpe"]
assert validate.report(rets, 1, extra_cost_bps=50)["expectancy"] < 0
assert abs(validate.max_drawdown([0.1, -0.5, 0.1]) - 0.5) < 1e-12
print("python ok")
