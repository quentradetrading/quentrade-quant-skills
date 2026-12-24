"""Fitur order flow dan order book. Hanya standard library.

Trade : (qty_base, taker_is_buy)
Book  : list (price, qty_base), bids menurun, asks menaik
"""
from math import sqrt


def volume_delta(trades):
    buy = sum(q for q, is_buy in trades if is_buy)
    sell = sum(q for q, is_buy in trades if not is_buy)
    total = buy + sell
    return {"delta": buy - sell, "total": total, "ratio": (buy - sell) / total if total else 0.0}


def book_imbalance(bids, asks, levels=10):
    b = sum(q for _, q in bids[:levels])
    a = sum(q for _, q in asks[:levels])
    return (b - a) / (b + a) if a + b else 0.0


def microprice(bids, asks):
    (bp, bq), (ap, aq) = bids[0], asks[0]
    return (ap * bq + bp * aq) / (bq + aq)


def ofi_step(prev, cur):
    """Order flow imbalance antar dua update. Argumen: (bid_px, bid_qty, ask_px, ask_qty)."""
    pb0, qb0, pa0, qa0 = prev
    pb, qb, pa, qa = cur
    e = 0.0
    if pb >= pb0:
        e += qb
    if pb <= pb0:
        e -= qb0
    if pa <= pa0:
        e -= qa
    if pa >= pa0:
        e += qa0
    return e


def zscore(history, value):
    """history tidak boleh memuat value (hindari look-ahead)."""
    n = len(history)
    if n < 2:
        return None
    mean = sum(history) / n
    sd = sqrt(sum((x - mean) ** 2 for x in history) / (n - 1))
    return (value - mean) / sd if sd else None
