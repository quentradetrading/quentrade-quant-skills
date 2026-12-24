//! Fitur order flow. Qty selalu dalam base asset (normalisasi kontrak sebelum masuk sini).

#[derive(Clone, Copy)]
pub struct Top {
    pub bid_px: f64,
    pub bid_qty: f64,
    pub ask_px: f64,
    pub ask_qty: f64,
}

/// (delta, total) dari trade (qty, taker_is_buy).
pub fn volume_delta(trades: &[(f64, bool)]) -> (f64, f64) {
    trades.iter().fold((0.0, 0.0), |(d, t), &(q, buy)| {
        (if buy { d + q } else { d - q }, t + q)
    })
}

pub fn imbalance(bids: &[(f64, f64)], asks: &[(f64, f64)], levels: usize) -> Option<f64> {
    let b: f64 = bids.iter().take(levels).map(|l| l.1).sum();
    let a: f64 = asks.iter().take(levels).map(|l| l.1).sum();
    (a + b > 0.0).then(|| (b - a) / (a + b))
}

pub fn microprice(t: Top) -> Option<f64> {
    let q = t.bid_qty + t.ask_qty;
    (q > 0.0).then(|| (t.ask_px * t.bid_qty + t.bid_px * t.ask_qty) / q)
}

pub fn ofi_step(p: Top, c: Top) -> f64 {
    let mut e = 0.0;
    if c.bid_px >= p.bid_px {
        e += c.bid_qty;
    }
    if c.bid_px <= p.bid_px {
        e -= p.bid_qty;
    }
    if c.ask_px <= p.ask_px {
        e -= c.ask_qty;
    }
    if c.ask_px >= p.ask_px {
        e += p.ask_qty;
    }
    e
}

/// `history` tidak boleh memuat `value`.
pub fn zscore(history: &[f64], value: f64) -> Option<f64> {
    if history.len() < 2 {
        return None;
    }
    let n = history.len() as f64;
    let mean = history.iter().sum::<f64>() / n;
    let sd = (history.iter().map(|x| (x - mean).powi(2)).sum::<f64>() / (n - 1.0)).sqrt();
    (sd > 0.0).then(|| (value - mean) / sd)
}
