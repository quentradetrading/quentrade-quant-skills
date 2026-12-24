# Quentrade Quant Skills

[![Skills](https://img.shields.io/badge/skills-4-00ff88?style=for-the-badge&labelColor=0a0a0a)](./packages)
![Version](https://img.shields.io/badge/version-0.1.0-00d4ff?style=for-the-badge&labelColor=0a0a0a)
[![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge&labelColor=0a0a0a)](./LICENSE)
![Node](https://img.shields.io/badge/node-%3E%3D18-339933?style=for-the-badge&logo=nodedotjs&logoColor=white&labelColor=0a0a0a)

![Rust](https://img.shields.io/badge/Rust-000000?style=flat-square&logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Pine Script](https://img.shields.io/badge/Pine%20Script-v6-131722?style=flat-square&logo=tradingview&logoColor=white)
![Exchanges](https://img.shields.io/badge/Exchanges-11%20terdaftar-orange?style=flat-square)
![Webhook](https://img.shields.io/badge/Webhook-Dry--Run%20Default-10b981?style=flat-square)

Agent Skills berstandar riset kuantitatif untuk trading kripto yang terintegrasi dengan **Quentrade Signal Bot**. Skill ini memaksa AI coding agent bekerja dengan urutan rekayasa yang disiplin: **Hipotesis → Data → Biaya → Risiko → Validasi → Eksekusi**.

[Daftar Skill](#daftar-skill) • [Instalasi](#instalasi) • [AI Agents](#lokasi-pemasangan--cli) • [Contoh Prompt](#cara-memakai) • [Integrasi Quentrade](#integrasi-quentrade) • [Pengembangan](#pengembangan--kontribusi)

---

## Alur Kerja Disiplin

```mermaid
flowchart LR
    A["1. Hipotesis & Rezim"] --> B["2. Data & Order Flow"]
    B --> C["3. Biaya, Fee & Slippage"]
    C --> D["4. Risk Gate & Sizing"]
    D --> E["5. Validasi (WF / PSR / DSR)"]
    E --> F["6. Signal Bot (Dry-Run First)"]
```

---

## Daftar Skill

| Paket | Bahasa / Fokus | Kemampuan Utama | Direktori |
| :--- | :--- | :--- | :--- |
| `quentrade-quant-rust` | Rust | Order flow, order book imbalance, risk gate, payload Quentrade, starter crate `quant-core` yang teruji | [quentrade-quant-rust](./packages/quentrade-quant-rust) |
| `quentrade-quant-python` | Python | Riset data historis, kalkulasi fitur order flow (`orderflow.py`), klien webhook mode dry-run | [quentrade-quant-python](./packages/quentrade-quant-python) |
| `quentrade-quant-pine-script` | Pine Script v6 | Strategi non-repaint, proxy volume delta, filter HTF (`htf_delta_breakout.pine`), template alert webhook | [quentrade-quant-pine-script](./packages/quentrade-quant-pine-script) |
| `quentrade-quant-backtesting` | Backtesting & Stats | Engine konservatif (`engine.py`), walk-forward, PSR, Deflated Sharpe, bootstrap (`validate.py`) | [quentrade-quant-backtesting](./packages/quentrade-quant-backtesting) |

---

## Instalasi

### Dari npm (setelah paket diterbitkan)

Pasang satu skill sesuai kebutuhan:

```bash
npm install -g quentrade-quant-rust
quentrade-quant-rust install
```

Atau pasang keempat skill sekaligus:

```bash
npm install -g \
  quentrade-quant-rust \
  quentrade-quant-python \
  quentrade-quant-pine-script \
  quentrade-quant-backtesting

quentrade-quant-rust install
quentrade-quant-python install
quentrade-quant-pine-script install
quentrade-quant-backtesting install
```

> [!NOTE]
> Perintah `install` dijalankan terpisah karena **npm 12** memblokir *install script* secara default. Pada npm versi lama, skill otomatis terpasang saat `postinstall` dan perintah `install` tetap aman dijalankan ulang.

### Pasang dari clone GitHub (sebelum terbit di npm)

```bash
git clone https://github.com/quentradetrading/quentrade-quant-skills.git
cd quentrade-quant-skills
npm install -g ./packages/quentrade-quant-rust
quentrade-quant-rust install
```

---

## Lokasi Pemasangan & CLI

Tanpa flag `--agent`, installer otomatis mendeteksi folder agent yang ada di mesin kamu. Jika tidak ada yang terdeteksi, pemasangan diarahkan ke `claude` dan `codex`.

| AI Agent | Flag `--agent` | Lokasi Folder Global |
| :--- | :--- | :--- |
| Claude Code | `claude` | `~/.claude/skills` |
| Codex | `codex` | `~/.agents/skills` |
| Cursor | `cursor` | `~/.cursor/skills` |
| OpenCode | `opencode` | `~/.config/opencode/skills` |
| Google Antigravity | `antigravity` | `~/.gemini/config/skills` |
| Hermes | `hermes` | `~/.hermes/skills` |

```bash
quentrade-quant-rust install --agent antigravity,cursor   # Pasang ke agent tertentu
quentrade-quant-rust install --agent all                  # Pasang ke semua agent yang didukung
quentrade-quant-rust install --project                    # Pasang ke .claude/skills & .agents/skills proyek
quentrade-quant-rust install --dry-run                    # Simulasi tanpa menulis file
quentrade-quant-rust install --force                      # Timpa folder skill yang sudah ada
quentrade-quant-rust status                               # Cek status pemasangan & versi
quentrade-quant-rust uninstall                            # Hapus skill sebelum npm uninstall -g
```

> [!TIP]
> Selalu jalankan `uninstall` sebelum `npm uninstall -g`, dan jalankan ulang `install` setelah memperbarui versi paket. Jika agent membaca lebih dari satu folder global sehingga skill tampil ganda, arahkan ke satu target saja lewat `--agent`.

---

## Cara Memakai

Buka sesi baru pada AI agent kamu, lalu berikan prompt seperti biasa atau panggil nama skill-nya:

```text
Gunakan quentrade-quant-rust: scanner order flow Binance Futures, filter HTF 1H, dry-run ke Quentrade.
```

```text
Gunakan quentrade-quant-pine-script: strategi breakout BTCUSDT 15m dengan filter 4H dan alert Quentrade.
```

```text
Gunakan quentrade-quant-backtesting: nilai trades.csv ini, saya sudah mencoba 40 kombinasi parameter.
```

---

## Cakupan Metodologi & Exchange

- **Mikrostruktur & Order Flow**: Volume Delta, Cumulative Volume Delta (CVD), Absorption, Order Book Imbalance, Microprice, Order Flow Imbalance (OFI), Market Impact.
- **Konteks Pasar & Risk**: Multi-Timeframe (HTF) Regime Filtering, Funding Rate & Open Interest, Gamma Exposure Opsi, Market Making Avellaneda-Stoikov, Fee Modeling, Position Sizing, Risk Gate.
- **Validasi Statistik**: Walk-Forward Analysis, Probabilistic Sharpe Ratio (PSR), Deflated Sharpe Ratio (DSR), Bootstrap Resampling.

### Exchange Terdaftar (11 di `core/exchanges.json`)

| Exchange | Market | Exchange | Market |
| :--- | :--- | :--- | :--- |
| Binance | Spot, Futures | KuCoin | Spot, Futures |
| Indodax | Spot | Bybit | Spot, Futures |
| Tokocrypto | Spot | MEXC | Spot, Futures |
| Bittime | Spot | Gate.io | Spot, Futures |
| OKX | Spot, Futures | Bitunix | Futures |
| Bitget | Spot, Futures | +4 slot lainnya | Quentrade mendukung 15 |

Untuk menambahkan 4 exchange sisanya, perbarui [`core/exchanges.json`](./core/exchanges.json) lalu jalankan `npm run sync`.

---

## Integrasi Quentrade

- **Webhook Endpoint**: `https://quentrade.com/api/v1/signal_bots/webhooks`
- **Referensi Spesifikasi**: [`core/quentrade-integration.md`](./core/quentrade-integration.md)
- **Keamanan Eksekusi**: Mode default seluruh klien pengirim & template webhook adalah `dry-run` sebelum diaktifkan ke eksekusi live.

---

## Pengembangan & Kontribusi

```text
quentrade-quant-skills/
├── core/        # Sumber bersama (installer, exchanges, protokol & referensi)
├── packages/    # 4 paket npm berdiri sendiri (berkas spesifik di packages/<nama>/skill/)
├── scripts/     # sync.js untuk menyinkronkan core/ ke seluruh packages/
└── test/        # Uji otomatis installer JS & modul kuantitatif Python
```

Edit berkas bersama **hanya** di `core/`, lalu sinkronkan ke seluruh paket dengan `npm run sync`.

```bash
npm run sync
npm test
cargo test --manifest-path packages/quentrade-quant-rust/skill/assets/quant-core/Cargo.toml
```

### Menerbitkan ke npm

1. Pastikan seluruh pengujian lulus: `npm test`
2. Naikkan `version` di setiap `packages/*/package.json` sebelum rilis ulang.
3. Login dengan akun npm yang sudah mengaktifkan **2FA (`auth-and-writes`)**:

```bash
npm login
npm publish --workspaces --access public
```

---

## Batasan & Peringatan Risiko

- Data adapter per exchange belum disertakan sebagai kode jadi; skill memandu agent membangunnya sesuai spesifikasi exchange.
- Endpoint di [`core/exchanges.json`](./core/exchanges.json) belum diuji lewat panggilan jaringan live (kolom `status` menunjukkan tingkat pemeriksaannya).
- Template Pine Script belum dikompilasi di TradingView.
- Klien webhook contoh belum diuji terhadap server live Quentrade.
- Template bukan strategi yang terbukti menguntungkan.

> [!WARNING]
> **Peringatan Risiko**: Trading kripto — terutama futures dengan leverage — dapat menghilangkan seluruh modal. Proyek ini adalah alat bantu rekayasa perangkat lunak, **bukan nasihat keuangan atau investasi**.

---

## Lisensi

Dirilis di bawah lisensi [MIT](./LICENSE) © 2026 **QUENTRADE TRADING**.
