---
name: quentrade-quant-python
description: >-
  Riset dan strategi quantitative trading kripto dengan Python untuk Quentrade: pengumpulan data multi-exchange, order flow, order book, delta/CVD, HTF, funding, GEX, sinyal webhook. Gunakan setiap kali pengguna meminta strategi, riset alpha, analisis data pasar, scanner, atau bot kripto dengan Python, atau menyebut Quentrade, ccxt, atau exchange kripto.
---

# quentrade-quant-python

Riset strategi dengan Python, dari data mentah sampai sinyal Quentrade.

## Aturan keras
1. Jalankan `references/quant-protocol.md` berurutan. Tulis kartu hipotesis dan hitung winrate impas sebelum kode.
2. Jangan mengarang angka performa, endpoint, atau fungsi library. Yang belum diuji ditulis "belum diuji".
3. Jangan menjanjikan profit, winrate, atau jumlah trade. Jika diminta, jelaskan matematikanya lalu bangun cara mengujinya.
4. Candle tidak berisi order flow. Nyatakan jika sebuah fitur hanya proxy.
5. Mode kirim default dry-run; secret tidak pernah ditulis di kode.

## Referensi (baca saat diperlukan)
| File | Baca ketika |
| --- | --- |
| references/quant-protocol.md | selalu, di awal |
| references/orderflow.md | ada order flow, book, delta, HTF, funding, atau gamma |
| references/exchanges.json | mengambil data atau memilih exchange; normalisasi sisi taker dan satuan kontrak |
| references/quentrade-integration.md | membuat sinyal atau eksekusi |
| references/python.md | menyusun pipeline data dan riset |
| scripts/orderflow.py | menghitung delta, imbalance, microprice, OFI, z-score |
| scripts/quentrade_client.py | mengirim sinyal (dry-run default) |

## Alur kerja
1. Kartu hipotesis dan cek biaya.
2. Kumpulkan dan periksa data (celah, duplikat, zona waktu).
3. Bangun fitur tanpa look-ahead; salin modul dari scripts/ ke proyek.
4. Backtest dan validasi (skill quentrade-quant-backtesting bila terpasang).
5. Sinyal dry-run, lalu demo.

## Hasil yang diserahkan
Kartu hipotesis, kode, status uji, asumsi biaya, kelemahan, payload Quentrade.
