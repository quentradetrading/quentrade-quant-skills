# Quentrade Quant Skills

![Skills](https://img.shields.io/badge/skills-4-2ea44f)
![Version](https://img.shields.io/badge/version-0.1.0-blue)
![License](https://img.shields.io/badge/license-MIT-blue)
![Node](https://img.shields.io/badge/node-%3E%3D18-339933?logo=nodedotjs&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Pine Script](https://img.shields.io/badge/Pine%20Script-v6-131722?logo=tradingview&logoColor=white)
![Exchanges](https://img.shields.io/badge/exchange%20terdaftar-11-orange)

Agent Skills untuk quantitative trading kripto yang terintegrasi dengan Quentrade Signal Bot. Skill ini membuat AI coding agent bekerja dengan urutan yang disiplin: hipotesis, data, biaya, risiko, validasi, baru eksekusi.

## Daftar skill

| Paket | Isi |
| --- | --- |
| `quentrade-quant-rust` | Order flow, order book, risk gate, payload Quentrade, crate awal yang teruji |
| `quentrade-quant-python` | Riset data, fitur order flow, klien webhook dengan mode dry-run |
| `quentrade-quant-pine-script` | Pine v6 non-repaint, proxy delta, template alert webhook |
| `quentrade-quant-backtesting` | Engine konservatif, walk-forward, PSR, Deflated Sharpe, bootstrap |

## Instalasi

Setelah paket diterbitkan ke npm:

```bash
npm install -g quentrade-quant-rust
quentrade-quant-rust install
```

Semua sekaligus:

```bash
npm install -g quentrade-quant-rust quentrade-quant-python quentrade-quant-pine-script quentrade-quant-backtesting
quentrade-quant-rust install
quentrade-quant-python install
quentrade-quant-pine-script install
quentrade-quant-backtesting install
```

Perintah `install` ditulis terpisah karena npm 12 memblokir install script secara default. Pada npm lama, skill terpasang otomatis dan perintah ini aman dijalankan ulang.

Sebelum terbit ke npm, pasang dari hasil clone:

```bash
git clone https://github.com/quentradetrading/quentrade-quant-skills.git
cd quentrade-quant-skills
npm install -g ./packages/quentrade-quant-rust
quentrade-quant-rust install
```

### Lokasi pemasangan

| Agent | `--agent` | Folder global |
| --- | --- | --- |
| Claude Code | `claude` | `~/.claude/skills` |
| Codex | `codex` | `~/.agents/skills` |
| Cursor | `cursor` | `~/.cursor/skills` |
| OpenCode | `opencode` | `~/.config/opencode/skills` |
| Google Antigravity | `antigravity` | `~/.gemini/config/skills` |
| Hermes | `hermes` | `~/.hermes/skills` |

Tanpa `--agent`, skill dipasang ke agent yang foldernya terdeteksi. Jika tidak ada, ke `claude` dan `codex`.

```bash
quentrade-quant-rust install --agent antigravity,cursor
quentrade-quant-rust install --agent all
quentrade-quant-rust install --project      # .claude/skills dan .agents/skills di proyek
quentrade-quant-rust status
quentrade-quant-rust uninstall
```

Jalankan `uninstall` sebelum `npm uninstall -g`. Setelah memperbarui paket, jalankan `install` lagi. Sebagian agent membaca lebih dari satu folder; jika skill tampil ganda, pasang hanya ke satu dengan `--agent`.

## Cara memakai

Buka sesi baru di agent, lalu minta seperti biasa atau sebut nama skill:

```text
Gunakan quentrade-quant-rust: scanner order flow Binance Futures, filter HTF 1H, dry-run ke Quentrade.
Gunakan quentrade-quant-pine-script: strategi breakout BTCUSDT 15m dengan filter 4H dan alert Quentrade.
Gunakan quentrade-quant-backtesting: nilai trades.csv ini, saya sudah mencoba 40 kombinasi parameter.
```

## Cakupan

Volume delta, CVD, absorption, order book imbalance, microprice, OFI, impact, HTF dan rezim, funding dan open interest, gamma exposure opsi, Avellaneda-Stoikov, biaya, ukuran posisi, validasi statistik.

Exchange terdaftar: Binance, Indodax, Tokocrypto, Bittime, OKX, Bitget, KuCoin, Bybit, MEXC, Gate.io, Bitunix. Quentrade disebut mendukung 15; tambahkan sisanya di `core/exchanges.json` lalu jalankan `npm run sync`.

## Integrasi Quentrade

Endpoint `https://quentrade.com/api/v1/signal_bots/webhooks`. Detail di `core/quentrade-integration.md`. Mode default semua kode pengirim adalah dry-run.

## Pengembangan

```bash
npm test
cargo test --manifest-path packages/quentrade-quant-rust/skill/assets/quant-core/Cargo.toml
```

Edit berkas bersama hanya di `core/`, lalu `npm run sync`. Berkas khusus skill ada di `packages/<nama>/skill/`.

## Menerbitkan

```bash
npm login
npm test
npm publish --workspaces --access public
```

Naikkan `version` tiap paket sebelum menerbitkan ulang.

## Batasan

* Data adapter per exchange belum disertakan sebagai kode; skill memandu agent membuatnya.
* Endpoint di `exchanges.json` belum diuji lewat panggilan jaringan. Kolom `status` menunjukkan tingkat pemeriksaannya.
* Template Pine belum dikompilasi di TradingView.
* Klien webhook belum diuji terhadap server Quentrade.
* Template bukan strategi yang terbukti menguntungkan.

## Peringatan risiko

Trading kripto, terutama futures dengan leverage, dapat menghilangkan seluruh modal. Proyek ini alat bantu rekayasa, bukan nasihat keuangan.

## Lisensi

MIT
