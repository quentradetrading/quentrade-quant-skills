---
name: quentrade-quant-rust
description: >-
  Quantitative trading kripto dalam Rust untuk Quentrade: order flow, order book, delta/CVD, OFI, HTF, risk engine, eksekusi webhook. Gunakan setiap kali pengguna meminta bot, strategi, scalping, scanner, executor, atau market data WebSocket kripto dalam Rust, termasuk bila hanya menyebut exchange (Binance, Indodax, Bybit, OKX, dll) atau Quentrade tanpa kata quant.
---

# quentrade-quant-rust

Membangun strategi dan eksekutor Rust yang bisa diuji dan aman disambungkan ke Quentrade.

## Aturan keras
1. Jalankan `references/quant-protocol.md` berurutan. Tulis kartu hipotesis dan hitung winrate impas sebelum kode.
2. Jangan mengarang angka performa, endpoint, atau fungsi library. Yang belum diuji ditulis "belum diuji".
3. Jangan menjanjikan profit, winrate, atau jumlah trade. Jika diminta, jelaskan matematikanya lalu bangun cara mengujinya.
4. Candle tidak berisi order flow. Nyatakan jika sebuah fitur hanya proxy.
5. Mode kirim default dry-run; secret tidak pernah ditulis di kode.
6. Kode fitur dan sinyal yang sama dipakai backtest dan live. Jalankan `cargo test` sebelum menyerahkan.

## Referensi (baca saat diperlukan)
| File | Baca ketika |
| --- | --- |
| references/quant-protocol.md | selalu, di awal |
| references/orderflow.md | ada order flow, book, delta, HTF, funding, atau gamma |
| references/exchanges.json | mengambil data atau memilih exchange; normalisasi sisi taker dan satuan kontrak |
| references/quentrade-integration.md | membuat sinyal atau eksekusi |
| references/rust.md | merancang arsitektur, WebSocket, pengiriman sinyal |
| assets/quant-core/ | crate awal: fitur order flow, risiko, payload Quentrade. Salin ke proyek, jangan ditulis ulang |

## Alur kerja
1. Periksa proyek yang ada dan versi toolchain.
2. Kartu hipotesis dan cek biaya.
3. Data layer per exchange dengan adapter terpisah, keluaran dinormalisasi (qty base, sisi taker, UTC).
4. Fitur dan sinyal murni (tanpa I/O) disertai unit test.
5. Risk gate, lalu executor dry-run.
6. Rekam data, replay, validasi (skill quentrade-quant-backtesting bila terpasang).

## Hasil yang diserahkan
Kartu hipotesis, kode, status uji, asumsi biaya, kelemahan, payload Quentrade.
