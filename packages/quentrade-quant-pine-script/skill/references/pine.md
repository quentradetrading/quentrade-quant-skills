# Aturan Pine Script v6

## Non-repaint
* HTF: `request.security(syminfo.tickerid, htf, expr[1], lookahead = barmerge.lookahead_on)`. Offset [1] wajib bila memakai lookahead_on.
* Sinyal dikonfirmasi di `barstate.isconfirmed`. Pivot baru diketahui setelah bar kanannya lengkap.
* Jangan memakai `calc_on_every_tick` untuk hasil yang harus sama antara historis dan live.

## Batas Pine
* Tidak ada order book (imbalance, microprice, OFI) dan tidak ada option chain (GEX). Jika strategi membutuhkannya, gunakan skill Python atau Rust.
* Delta dari `request.security_lower_tf` adalah proxy dari arah candle intrabar. Riwayat intrabar terbatas, jadi bar lama bisa tanpa sinyal.
* Jika referensi Pine terbaru menyediakan data footprint untuk paket pengguna, cek dokumentasinya dulu; jangan menulis fungsi dari ingatan.

## Backtest
* Selalu isi commission dan slippage; default strategy adalah tanpa biaya.
* Order market diisi di open bar berikutnya. Stop dan target dalam satu bar ditentukan emulator broker, bisa berbeda dari kenyataan; periksa dengan Bar Magnifier bila tersedia.
* Funding dan likuidasi futures tidak dihitung.

## Alert Quentrade
* Sinyal Kustom: pesan alert `{{strategy.order.alert_message}}`, tiap order memberi `alert_message` JSON sendiri.
* Mode Strategi TradingView: pakai JSON placeholder di quentrade-integration.md, tanpa quantity.
* Buat ulang alert setiap kali script atau input berubah, karena alert memakai salinan saat dibuat.
* Exit yang dikelola Quentrade (TP/SL dashboard) dan exit dari Pine bisa bertabrakan; pilih satu sebagai utama.

Script tidak bisa dikompilasi di luar TradingView: nyatakan belum dikompilasi sampai pengguna menempelkannya di Pine Editor, lalu perbaiki dari pesan error.
