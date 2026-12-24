"""Pengirim sinyal Quentrade (mode Sinyal Kustom). Default dry-run.

Environment: QUENTRADE_BOT_ID, QUENTRADE_SECRET, QUENTRADE_LIVE=1 untuk kirim sungguhan.
"""
import json
import math
import os
import urllib.request

URL = "https://quentrade.com/api/v1/signal_bots/webhooks"
ACTIONS = {"entry_long", "exit_long", "entry_short", "exit_short"}


def build_payload(action, pair, market_type, quote_amount=None, order_type="market",
                  price=None, leverage=None):
    if action not in ACTIONS:
        raise ValueError(f"action tidak dikenal: {action}")
    if market_type not in ("spot", "futures"):
        raise ValueError("market_type harus spot atau futures")
    if market_type == "spot" and action.endswith("short"):
        raise ValueError("spot tidak mendukung short")

    def positive(name, value):
        if not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
            raise ValueError(f"{name} harus angka > 0")
        return value

    body = {"action": action, "pair": pair, "market_type": market_type, "order_type": order_type}
    if action.startswith("entry"):
        body["quote_amount"] = positive("quote_amount", quote_amount)
    if order_type == "limit":
        body["price"] = positive("price", price)
    elif order_type != "market":
        raise ValueError("order_type harus market atau limit")
    if market_type == "futures" and leverage is not None:
        if not isinstance(leverage, int) or not 1 <= leverage <= 125:
            raise ValueError("leverage harus bilangan bulat 1..125")
        body["leverage"] = leverage
    return body


class QuentradeClient:
    def __init__(self, live=None):
        self.live = os.getenv("QUENTRADE_LIVE") == "1" if live is None else live
        self._sent = set()  # simpan ke disk/DB untuk produksi

    def send(self, signal_id, payload):
        """signal_id unik, misalnya 'BTCUSDT:entry_long:<waktu_tutup_bar>'."""
        if signal_id in self._sent:
            return {"status": "duplicate_skipped"}
        if not self.live:
            self._sent.add(signal_id)
            return {"status": "dry_run", "payload": payload}
        body = dict(payload, bot_id=os.environ["QUENTRADE_BOT_ID"],
                    secret=os.environ["QUENTRADE_SECRET"])
        req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"}, method="POST")
        # Ditandai sebelum kirim dan tidak di-retry: setelah timeout order mungkin sudah masuk.
        self._sent.add(signal_id)
        with urllib.request.urlopen(req, timeout=10) as res:
            return {"status": "sent", "http": res.status, "body": res.read().decode()}
