//! Payload mode Sinyal Kustom. Pengiriman HTTP ada di aplikasi (lihat references/rust.md).
use serde::Serialize;

pub const WEBHOOK_URL: &str = "https://quentrade.com/api/v1/signal_bots/webhooks";

#[derive(Serialize, Clone, Copy, PartialEq, Debug)]
#[serde(rename_all = "snake_case")]
pub enum Action {
    EntryLong,
    ExitLong,
    EntryShort,
    ExitShort,
}

#[derive(Serialize, Clone, Copy, PartialEq, Debug)]
#[serde(rename_all = "lowercase")]
pub enum Market {
    Spot,
    Futures,
}

/// Market order saja. Tidak menurunkan Debug agar secret tidak ikut ter-log.
#[derive(Serialize)]
pub struct Signal<'a> {
    pub bot_id: &'a str,
    pub secret: &'a str,
    pub action: Action,
    pub pair: &'a str,
    pub market_type: Market,
    pub order_type: &'static str,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub quote_amount: Option<f64>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub leverage: Option<u8>,
}

impl Signal<'_> {
    pub fn validate(&self) -> Result<(), &'static str> {
        let short = matches!(self.action, Action::EntryShort | Action::ExitShort);
        let entry = matches!(self.action, Action::EntryLong | Action::EntryShort);
        if self.market_type == Market::Spot && (short || self.leverage.is_some()) {
            return Err("spot tidak mendukung short atau leverage");
        }
        if entry && !self.quote_amount.map_or(false, |q| q.is_finite() && q > 0.0) {
            return Err("entry wajib quote_amount > 0");
        }
        if !entry && self.quote_amount.is_some() {
            return Err("exit tidak memakai quote_amount");
        }
        if self.leverage.map_or(false, |l| !(1..=125).contains(&l)) {
            return Err("leverage harus 1..125");
        }
        if self.order_type != "market" {
            return Err("hanya market order");
        }
        Ok(())
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::{orderflow::*, risk::*};

    fn sig(action: Action, market: Market, quote: Option<f64>) -> Signal<'static> {
        Signal { bot_id: "b", secret: "s", action, pair: "BTC/USDT", market_type: market,
                 order_type: "market", quote_amount: quote, leverage: None }
    }

    #[test]
    fn payload() {
        let s = sig(Action::EntryLong, Market::Spot, Some(10.0));
        assert!(s.validate().is_ok());
        let j = serde_json::to_string(&s).unwrap();
        assert!(j.contains("\"action\":\"entry_long\"") && !j.contains("leverage"));
        assert!(sig(Action::EntryShort, Market::Spot, Some(10.0)).validate().is_err());
        assert!(sig(Action::EntryLong, Market::Spot, Some(f64::NAN)).validate().is_err());
        assert!(sig(Action::ExitLong, Market::Spot, None).validate().is_ok());
    }

    #[test]
    fn features() {
        assert_eq!(volume_delta(&[(2.0, true), (1.0, false)]), (1.0, 3.0));
        assert_eq!(imbalance(&[(99.0, 3.0)], &[(101.0, 1.0)], 5), Some(0.5));
        let p = Top { bid_px: 99.0, bid_qty: 1.0, ask_px: 101.0, ask_qty: 1.0 };
        assert_eq!(ofi_step(p, Top { bid_qty: 3.0, ..p }), 2.0);
        assert_eq!(zscore(&[1.0, 2.0, 3.0], 4.0), Some(2.0));
        assert!(!may_open(-50.0, 50.0, 0, 3));
        assert!((breakeven_winrate(30.0, 30.0, 14.0).unwrap() - 44.0 / 60.0).abs() < 1e-12);
        assert_eq!(notional_for_risk(1000.0, 0.01, 0.0, 0.001), None);
    }
}
