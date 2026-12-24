# Validasi Backtest

## Urutan
1. Bekukan data: sumber, rentang, zona waktu UTC, cara menangani celah.
2. Tulis biaya: fee tier nyata, spread, slippage, funding.
3. Pisahkan data sebelum melihat hasil. Sisakan satu holdout yang hanya dipakai sekali.
4. Walk-forward (`engine.walk_forward`): optimasi di train, ukur di test, gabungkan hanya hasil test. Jika label trade bisa tumpang tindih, pakai embargo minimal selama horizon tahan.
5. Catat setiap percobaan parameter. Jumlahnya masuk ke `--trials`; simpangan baku Sharpe antar percobaan masuk ke `--sr-std`.
6. Jalankan `validate.py`, lalu ulangi dengan `--extra-cost-bps`.

## Membaca hasil
* `deflated_sharpe` adalah probabilitas, bukan Sharpe. Ambang ketat yang umum 0,95.
* Jika `sr_std_is_assumption` true, DSR hanya perkiraan kasar.
* Bootstrap mengasumsikan distribusi trade ke depan mirip sampel; rezim baru bisa lebih buruk.

## Jebakan
* Fill limit saat harga hanya menyentuh level: antrean belum tentu terisi.
* Intrabar tidak diketahui dari OHLC: anggap stop kena lebih dulu.
* Survivorship: hanya menguji koin yang masih hidup.
* Data book tidak bisa direkonstruksi dari candle.
* Futures tanpa funding dan likuidasi terlihat lebih baik dari kenyataan. `engine.py` tidak memodelkan keduanya; tambahkan sebelum menyimpulkan.
* Membandingkan dengan TradingView: samakan sumber data, warm-up indikator, urutan fill, fee dan slippage. Kecocokan 1:1 harus dibuktikan dengan membandingkan daftar trade, bukan diklaim.
