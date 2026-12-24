---
name: quentrade-quant-pine-script
description: >-
  Strategi quantitative Pine Script v6 di TradingView dengan HTF non-repaint, proxy volume delta, manajemen risiko, dan alert webhook Quentrade. Gunakan setiap kali pengguna meminta strategi atau indikator TradingView, Pine Script, perbaikan repaint, alert JSON, atau menghubungkan TradingView ke Quentrade.
---

# quentrade-quant-pine-script

Menulis strategi Pine v6 yang tidak repaint, memperhitungkan biaya, dan mengirim sinyal yang benar.

## Aturan keras
1. Jalankan `references/quant-protocol.md` berurutan. Tulis kartu hipotesis dan hitung winrate impas sebelum kode.
2. Jangan mengarang angka performa, endpoint, atau fungsi library. Yang belum diuji ditulis "belum diuji".
3. Jangan menjanjikan profit, winrate, atau jumlah trade. Jika diminta, jelaskan matematikanya lalu bangun cara mengujinya.
4. Candle tidak berisi order flow. Nyatakan jika sebuah fitur hanya proxy.
5. Mode kirim default dry-run; secret tidak pernah ditulis di kode.
6. Selalu v6 dan `strategy()` dengan commission serta slippage. Katakan bahwa order book dan gamma tidak tersedia di Pine.

## Referensi (baca saat diperlukan)
| File | Baca ketika |
| --- | --- |
| references/quant-protocol.md | selalu, di awal |
| references/orderflow.md | ada order flow, book, delta, HTF, funding, atau gamma |
| references/exchanges.json | mengambil data atau memilih exchange; normalisasi sisi taker dan satuan kontrak |
| references/quentrade-integration.md | membuat sinyal atau eksekusi |
| references/pine.md | selalu saat menulis Pine |
| assets/htf_delta_breakout.pine | titik awal struktur (HTF, delta proxy, risiko, alert) |

## Alur kerja
1. Kartu hipotesis dan cek biaya.
2. Tulis kondisi entry dan exit long serta short secara eksplisit.
3. Periksa repaint: HTF, pivot, lower timeframe, bar belum tutup.
4. Pasang alert_message atau JSON placeholder sesuai mode bot.
5. Minta pengguna mengompilasi dan membaca Strategy Tester; validasi ekspor trade bila perlu.

## Hasil yang diserahkan
Kartu hipotesis, kode, status uji, asumsi biaya, kelemahan, payload Quentrade.
