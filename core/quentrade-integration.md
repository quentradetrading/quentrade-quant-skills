# Integrasi Quentrade Signal Bot

Endpoint: `POST https://quentrade.com/api/v1/signal_bots/webhooks`
Sumber: dokumentasi Signal Bot Quentrade. Jika dokumentasi terbaru berbeda, ikuti dokumentasi terbaru.

## Dua mode, jangan dicampur

### Sinyal Kustom (disarankan, aksi eksplisit)

```json
{
  "bot_id": "BOT_ID",
  "secret": "BOT_SECRET",
  "action": "entry_long",
  "pair": "BTC/USDT",
  "market_type": "futures",
  "quote_amount": 10,
  "order_type": "market",
  "leverage": 3
}
```

| Field | Aturan |
| --- | --- |
| action | entry_long, exit_long, entry_short, exit_short |
| market_type | spot atau futures. Spot tidak bisa short dan mengabaikan leverage |
| quote_amount | hanya untuk entry; angka dengan desimal titik |
| order_type | market atau limit |
| price | wajib untuk limit; jangan dikirim untuk market |
| leverage | hanya futures, 1 sampai 125 |

Exit menutup 100% posisi yang dilacak bot. Exit tanpa posisi terbuka ditolak.

### Strategi TradingView

```json
{
  "bot_id": "BOT_ID",
  "secret": "BOT_SECRET",
  "action": "{{strategy.order.action}}",
  "pair": "{{ticker}}",
  "order_id": "{{strategy.order.id}}"
}
```

`action` berupa buy/sell, ukuran dan leverage diatur dashboard, tanpa field quantity. Arti sell bergantung pada posisi dan setelan Arah: bisa menutup long atau membuka short. Set Arah dengan benar dan uji kasus reversal di demo.

## Aturan pengiriman yang wajib ada di kode

* Secret dan bot_id dibaca dari environment variable. Tidak pernah ditulis di kode, log, atau git.
* Mode default adalah dry-run. Kirim sungguhan hanya jika diaktifkan eksplisit.
* Validasi payload sebelum dikirim.
* Satu id sinyal (pair + aksi + waktu tutup bar) hanya dikirim sekali.
* Jangan retry otomatis setelah timeout: order mungkin sudah masuk. Perilaku deduplikasi di sisi server tidak didokumentasikan, jadi cek posisi dulu.
* Stop loss juga dipasang di dashboard sebagai pengaman jika pengirim sinyal mati.
* Exchange yang dipilih di dashboard menentukan tempat eksekusi. Sumber data sinyal sebaiknya exchange yang sama.

## Urutan uji

1. Dry-run dan baca payload.
2. Demo atau nominal spot terkecil: satu entry, satu exit.
3. Uji exit tanpa posisi, pair salah, dan bot dalam keadaan stop.
4. Baru futures, leverage rendah.

Bot harus sudah di-Start. Akses futures bergantung pada paket langganan.
