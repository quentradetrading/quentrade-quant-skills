# Order Flow, Order Book, Delta Volume, HTF, Gamma

## Daftar isi
1. Volume delta dan CVD
2. Absorption dan divergensi
3. Order book: imbalance, microprice, OFI
4. Impact (Kyle lambda)
5. HTF dan rezim
6. Funding, open interest, basis
7. Gamma
8. Cara menggabungkan

## 1. Volume delta dan CVD

```
delta = sum(qty trade dengan agresor beli) - sum(qty trade dengan agresor jual)
CVD   = akumulasi delta sejak titik anchor (sesi, hari UTC, atau event)
delta_ratio = delta / total_volume        (rentang -1 sampai 1)
```

Sisi agresor (taker) berbeda cara penandaannya di tiap exchange. Binance `m` / `isBuyerMaker` = true berarti agresornya PENJUAL. Lihat `exchanges.json` sebelum menghitung.

Deduplikasi dengan trade id. Setelah reconnect, isi celah lewat REST atau tandai jendela itu tidak valid.

## 2. Absorption dan divergensi

* Absorption: |z(delta)| tinggi, tetapi |return| kecil. Agresor diserap limit order.
* Divergensi: harga membuat high baru, CVD tidak. Ini konteks, bukan sinyal entry tunggal.

```
z(x_t) = (x_t - mean(x_{t-n..t-1})) / std(x_{t-n..t-1})
```

Jendela statistik tidak boleh mengikutsertakan bar yang sedang dinilai.

## 3. Order book

```
imbalance_N = (sum bid_qty_N - sum ask_qty_N) / (sum bid_qty_N + sum ask_qty_N)
microprice  = (ask_px * bid_qty + bid_px * ask_qty) / (bid_qty + ask_qty)
```

OFI (Cont, Kukanov, Stoikov) pada level terbaik, antar update n-1 ke n:

```
e_n =  [Pb_n >= Pb_n-1] * qb_n  -  [Pb_n <= Pb_n-1] * qb_n-1
     - [Pa_n <= Pa_n-1] * qa_n  +  [Pa_n >= Pa_n-1] * qa_n-1
OFI = sum e_n pada jendela waktu
```

Kebersihan data book:
* Bangun book lokal dari snapshot + update, cek nomor urut atau checksum sesuai dokumentasi exchange. Jika ada celah, buang book dan ambil snapshot ulang.
* Dinding besar bisa dibatalkan sebelum tersentuh (spoofing). Ukur umur level dan bandingkan dengan trade yang benar-benar terjadi.
* Prediksi dari book biasanya berumur sangat pendek. Bandingkan dengan latensi dan biaya sebelum dipakai.
* Jangan menjumlahkan book antar exchange tanpa menyamakan quote currency, satuan kontrak, dan waktu.

## 4. Impact

```
delta_mid = lambda * signed_volume + error
```

lambda besar berarti likuiditas tipis: perkecil ukuran posisi.

## 5. HTF dan rezim

HTF menentukan izin arah, LTF menentukan timing. Contoh pasangan: 4H untuk 15m, 1D untuk 1H. Rezim minimal: trend vs range (misalnya kemiringan EMA atau efficiency ratio) dan volatilitas tinggi vs rendah (percentile ATR). Hanya bar HTF yang sudah tutup.

## 6. Funding, open interest, basis

* Harga naik + OI naik: posisi baru masuk. Harga naik + OI turun: short covering. Ini interpretasi umum, uji dulu.
* Interval funding tidak selalu 8 jam dan bisa berbeda per pair. Ambil dari API, jangan dikunci di kode.
* APR funding kotor = rata-rata_rate_per_interval * interval_per_tahun.

## 7. Gamma (dua arti, jangan tertukar)

### 7a. Gamma exposure opsi (GEX)

```
GEX_strike = gamma * open_interest * ukuran_kontrak * spot^2 * 0.01 * tanda
```

Hasilnya perkiraan nilai hedging dealer per pergerakan 1%. `tanda` adalah ASUMSI posisi dealer (lazimnya call +1, put -1) yang tidak bisa diamati langsung. Selalu nyatakan asumsi ini. Perkiraan positif: hedging cenderung meredam gerak; negatif: cenderung memperbesar.

Data hanya bermakna untuk aset dengan pasar opsi likuid (terutama BTC dan ETH), misalnya dari Deribit, atau opsi di OKX, Bybit, Binance. Deribit boleh dipakai sebagai sumber sinyal walau eksekusi di exchange lain. Untuk altcoin tanpa opsi, tulis "GEX tidak tersedia"; jangan membuat proxy lalu menyebutnya gamma.

### 7b. Gamma sebagai risk aversion (Avellaneda-Stoikov)

```
reservation = s - q * g * sigma^2 * (T - t)
spread_total = g * sigma^2 * (T - t) + (2 / g) * ln(1 + g / k)
```

`g` di sini parameter preferensi risiko, bukan gamma opsi. Satuan s, sigma, T dan k harus konsisten. Market making butuh latensi rendah dan limit order; eksekusi lewat webhook tidak cocok untuk ini.

## 8. Cara menggabungkan

Susun berlapis, bukan menjumlahkan banyak indikator:

1. HTF dan rezim: boleh long, short, atau diam.
2. Lokasi: level yang ditentukan sebelumnya (VWAP, range high/low, value area).
3. Pemicu order flow: delta_ratio, OFI, atau absorption pada level itu.
4. Filter eksekusi: spread dan kedalaman cukup untuk ukuran order.

Uji kontribusi tiap lapis (ablation). Lapis yang tidak menambah ekspektasi out-of-sample dibuang.
