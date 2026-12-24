# Arsitektur Rust

```
ws market data -> book/trade state -> features -> signal -> risk gate -> executor -> Quentrade
                          \-> recorder (data untuk backtest dan replay)
```

## Aturan
* Satu task per koneksi, channel bounded. Jika konsumen tertinggal, tandai state basi; jangan diam-diam membuang update book.
* Reconnect dengan backoff, lalu snapshot ulang dan cek nomor urut. Selama belum sinkron, dilarang entry.
* Ping/pong sesuai dokumentasi tiap exchange.
* Angka harga dan qty order: gunakan desimal eksak (misalnya `rust_decimal`) dan bulatkan ke tick/step size. `f64` cukup untuk fitur statistik.
* Tidak ada `unwrap()` pada data dari jaringan.
* Backtest memakai kode fitur dan sinyal yang sama dengan live (replay rekaman).

## Kirim sinyal
Tambahkan `reqwest` (fitur json) dan `tokio`, sesuaikan versi dengan toolchain proyek.

```rust
signal.validate()?;
if live && sent.insert(signal_id) {
    client.post(WEBHOOK_URL).timeout(Duration::from_secs(10))
        .json(&signal).send().await?.error_for_status()?;
}
```

Tidak ada retry otomatis. Secret dari `std::env::var("QUENTRADE_SECRET")`.

Webhook HTTP menambah latensi. Strategi yang edge-nya hanya milidetik (market making, latency arbitrage) tidak cocok lewat jalur ini.
