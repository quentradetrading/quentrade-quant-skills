/// Notional dari risiko tetap. `stop` dan `cost` dalam fraksi (0.01 = 1%).
pub fn notional_for_risk(equity: f64, risk: f64, stop: f64, cost: f64) -> Option<f64> {
    let valid = equity > 0.0 && risk > 0.0 && risk < 1.0 && stop > 0.0 && cost >= 0.0;
    valid.then(|| equity * risk / (stop + cost))
}

pub fn breakeven_winrate(avg_win: f64, avg_loss: f64, cost: f64) -> Option<f64> {
    (avg_win + avg_loss > 0.0).then(|| (avg_loss + cost) / (avg_win + avg_loss))
}

/// Kill switch rugi harian dan jumlah posisi.
pub fn may_open(day_pnl: f64, max_daily_loss: f64, open: usize, max_open: usize) -> bool {
    day_pnl.is_finite() && day_pnl > -max_daily_loss.abs() && open < max_open
}
