# Protokol Quant Quentrade

Urutan wajib setiap kali membuat atau mengubah strategi. Tujuannya satu: strategi yang tidak punya edge harus ketahuan sebelum uang dipakai.

## Daftar isi
1. Kartu hipotesis
2. Data dan ketersediaannya
3. Aturan anti look-ahead dan HTF
4. Biaya dan ambang edge
5. Risiko dan ukuran posisi
6. Gerbang validasi
7. Format laporan

## 1. Kartu hipotesis (isi sebelum menulis kode)

```
Nama            :
Keluarga        : trend | mean-reversion | breakout | order-flow | carry/funding | stat-arb | market-making
Mekanisme       : siapa yang rugi di sisi seberang, dan mengapa mereka terus melakukannya
Venue & market  : exchange, spot/futures, pair
Horizon tahan   : detik / menit / jam / hari
HTF filter      :
Entry           : aturan numerik, tanpa kata "kuat", "ramai", "bagus"
Exit            : stop, target, time-stop, invalidasi sinyal
Biaya asumsi    : fee, spread, slippage, funding (bps)
Gugur jika      : angka yang membuat hipotesis ditolak
```

Jika kolom "Mekanisme" tidak bisa diisi, katakan bahwa ini percobaan eksploratif, bukan strategi.

Ambang (z-score, imbalance, ADX) adalah parameter yang harus diuji. Jangan menyebut angka bawaan sebagai "optimal".

## 2. Data dan ketersediaannya

| Fitur | Data minimum | Bisa dari candle OHLCV? |
| --- | --- | --- |
| Trend, ATR, momentum | OHLCV | Ya |
| Volume delta, CVD | trade tick dengan sisi agresor | Tidak (hanya proxy) |
| Imbalance, microprice, OFI | order book snapshot + update | Tidak |
| Absorption | trade tick + harga/book | Tidak |
| Funding, basis, OI | endpoint derivatif | Tidak |
| Gamma exposure (GEX) | option chain: gamma, open interest | Tidak |

Riwayat order book umumnya tidak disediakan endpoint publik. Strategi berbasis book harus merekam datanya sendiri dulu, lalu diuji dari rekaman itu. Jangan pernah mengarang data book historis dari candle.

## 3. Anti look-ahead dan HTF

* Keputusan pada waktu t hanya memakai data dengan timestamp <= t.
* Sinyal dihitung pada bar tertutup; eksekusi paling cepat pada bar berikutnya.
* Nilai HTF baru boleh dipakai setelah bar HTF tersebut tutup. Gabungkan data berdasarkan `close_time`, bukan `open_time`.
* Normalisasi (mean, std, percentile) memakai jendela bergulir ke belakang.
* Universe koin memakai daftar pada saat itu, termasuk yang sudah delisting.

## 4. Biaya dan ambang edge

```
biaya_bolak_balik_bps = fee_entry + fee_exit + spread + slippage_total + funding_selama_posisi
E[trade] = p * W - (1 - p) * L - biaya
winrate_impas = (L + biaya) / (W + L)
```

p = winrate, W = rata-rata untung kotor, L = rata-rata rugi kotor (positif). Semua dalam bps.

Hitung ini sebelum menulis strategi. Contoh: target 30 bps, stop 30 bps, biaya 14 bps berarti winrate impas 73,3%. Timeframe kecil sering gugur di langkah ini.

Winrate tinggi bukan bukti edge. Target sempit dengan stop lebar menghasilkan winrate tinggi sekaligus ekspektasi negatif. Jika pengguna meminta target winrate atau jumlah trade per hari, jelaskan hubungan di atas dan jangan menjanjikan angkanya.

## 5. Risiko dan ukuran posisi

```
notional = (ekuitas * risiko_per_trade) / (jarak_stop_fraksi + biaya_fraksi)
quote_amount = notional / leverage      (margin yang dikirim)
```

Periksa dulu di dashboard atau dokumentasi Quentrade apakah `quote_amount` diperlakukan sebagai margin atau notional untuk futures; jangan menebak pada akun live.

Batas yang wajib ada di kode: risiko per trade, jumlah posisi terbuka, eksposur total, rugi harian maksimal, kill switch saat data basi atau koneksi putus, dan harga likuidasi harus lebih jauh daripada stop. Dilarang martingale dan menambah posisi rugi tanpa batas.

Jika memakai Kelly, pakai pecahan kecil (misalnya seperempat) dan hanya setelah estimasi edge out-of-sample tersedia.

## 6. Gerbang validasi

| Tahap | Lolos jika |
| --- | --- |
| In-sample | ekspektasi bersih positif setelah biaya |
| Out-of-sample / walk-forward | tetap positif pada data yang belum disentuh |
| Stres biaya | tetap positif pada slippage 2x |
| Kestabilan parameter | parameter tetangga tidak langsung runtuh |
| Koreksi multiple testing | Deflated Sharpe dihitung dengan jumlah percobaan sebenarnya |
| Paper / demo | fill, slippage, dan latensi mendekati asumsi |
| Live mikro | modal kecil yang siap hilang |

Jumlah trade sedikit (di bawah sekitar 100) berarti belum cukup bukti; katakan apa adanya.

## 7. Format laporan

Setiap strategi yang diserahkan berisi: kartu hipotesis, kode, hasil uji (atau pernyataan tegas "belum diuji"), asumsi biaya, kelemahan yang diketahui, dan payload Quentrade. Jangan pernah menulis angka performa yang tidak dihasilkan dari eksekusi kode.
