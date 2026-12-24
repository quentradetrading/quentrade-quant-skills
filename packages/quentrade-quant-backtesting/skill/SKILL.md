---
name: quentrade-quant-backtesting
description: >-
  Backtesting dan validasi statistik strategi trading kripto: fee, slippage, walk-forward, embargo, Deflated Sharpe, PSR, bootstrap drawdown, deteksi overfitting dan look-ahead. Gunakan setiap kali pengguna meminta backtest, optimasi parameter, menilai hasil strategi, membandingkan dengan TradingView, atau bertanya apakah strategi layak dipakai live.
---

# quentrade-quant-backtesting

Menguji apakah sebuah strategi punya edge. Posisi awal: belum punya, sampai terbukti.

## Aturan keras
1. Jalankan `references/quant-protocol.md` berurutan. Tulis kartu hipotesis dan hitung winrate impas sebelum kode.
2. Jangan mengarang angka performa, endpoint, atau fungsi library. Yang belum diuji ditulis "belum diuji".
3. Jangan menjanjikan profit, winrate, atau jumlah trade. Jika diminta, jelaskan matematikanya lalu bangun cara mengujinya.
4. Candle tidak berisi order flow. Nyatakan jika sebuah fitur hanya proxy.
5. Mode kirim default dry-run; secret tidak pernah ditulis di kode.
6. Jangan mengoptimasi pada holdout. Catat jumlah percobaan parameter.

## Referensi (baca saat diperlukan)
| File | Baca ketika |
| --- | --- |
| references/quant-protocol.md | selalu, di awal |
| references/orderflow.md | ada order flow, book, delta, HTF, funding, atau gamma |
| references/exchanges.json | mengambil data atau memilih exchange; normalisasi sisi taker dan satuan kontrak |
| references/quentrade-integration.md | membuat sinyal atau eksekusi |
| references/validation.md | selalu sebelum menilai hasil |
| scripts/engine.py | backtest bar konservatif dan pembagi walk-forward |
| scripts/validate.py | metrik, PSR, Deflated Sharpe, stres biaya, bootstrap |

## Alur kerja
1. Audit kode strategi terhadap look-ahead dan biaya.
2. Jalankan backtest; simpan daftar trade berkolom `ret`.
3. `python scripts/validate.py trades.csv --trials N`, ulangi dengan `--extra-cost-bps`.
4. Berikan vonis: tolak, butuh data lagi, atau layak demo. Tidak ada vonis "pasti profit".

## Hasil yang diserahkan
Kartu hipotesis, kode, status uji, asumsi biaya, kelemahan, payload Quentrade.
