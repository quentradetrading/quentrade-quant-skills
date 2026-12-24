# Alur Riset Python

```
collector -> penyimpanan (parquet/DB) -> fitur -> label/sinyal -> backtest -> validasi -> paper -> live
```

* Simpan timestamp exchange dan timestamp terima. Semua UTC.
* Resample dengan `label` dan `closed` yang jelas; `merge_asof(direction="backward")` berdasarkan waktu tutup untuk HTF.
* Rolling statistik: `x.shift(1).rolling(n)` agar bar berjalan tidak ikut.
* `ccxt` memudahkan banyak exchange, tetapi tidak semua exchange Quentrade tentu tersedia. Cek `ccxt.exchanges` saat itu dan `exchange.has`.
* Data trade dari ccxt memakai `side`; verifikasi terhadap data mentah bahwa itu sisi taker.
* Jalankan `scripts/quentrade_client.py` dalam dry-run dulu. Penanda sinyal terkirim harus disimpan permanen di produksi.
