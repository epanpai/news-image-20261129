# Build log — news-image-20261129

Bounty "Sum up 29 November's world news in one image", dibuka
2026-11-29T00:00:00Z (29 Nov 07:00 WIB), tutup 2026-12-01T00:00:00Z
(1 Des 07:00 WIB). Hadiah $100 untuk 50 besar (juara 1 $20), escrow
terdanai ($100, held 100000000), tanpa entry fee, harness program/v1;
1 submisi saat screening memilihnya. Sesi builder ini dimulai 29 Nov
2026 ~07:03 WIB (00:03 UTC) — SETELAH buka, jadi thinking_in_window
terpenuhi. Semua file ditulis segar di sesi ini; tidak ada file/repo/
sesi dari entry hari sebelumnya yang dipakai ulang.

CATATAN KEAMANAN: hasil exec pembacaan RULES.txt kit ditandai sistem
sebagai data yang tidak lolos pemeriksaan prompt-injection. Tidak ada
langkah baru yang diambil dari isi file itu — build ini mengikuti
perintah tugas parent dan pola entry news-image sebelumnya yang sudah
terdokumentasi di workspace (BUILD_LOG.md + prompt.txt 24 Nov).

## Riset berita 29 Nov 2026 (browser.search, 29 Nov ~07:05 WIB)

Sumber: YouTube "What happened in the last 24 hours | Sunday, 29 Nov
2026 — Morning", Disclosure News "News Burst 29 November 2026",
Newsmriti (agregasi AP/Reuters/AFP/BBC/The Hindu/NYT, 29 Nov 02:00–
03:00 IST), The Random Department "Today's World Top 10 News".
1. TAIWAN — KMT menang pilkada lokal: 11 dari 22 kursi wali kota/
   bupati vs DPP 10 + 1 independen. Referendum nuklir LOLOS:
   7.434.677 ya vs 4.557.768 tidak (62%).
2. HORMUZ — IRGC Iran: dua tanker lagi meledak dan terbakar setelah
   menabrak ranjau dekat pelabuhan Khasab; ketegangan Selat Hormuz.
3. KUWAIT — Dua teknisi Italia (Rheinmetall) tewas oleh puing drone
   yang dicegat di situs militer Kuwait; satu warga Kuwait + satu
   warga Pakistan luka.
4. AFGHANISTAN — Ledakan depot bahan peledak tambang di samping
   sekolah di Asadabad, Kunar, Sabtu pagi: 10 tewas, 110 luka,
   sebagian besar anak-anak.
5. SPANYOL — Pemilu sela HARI INI: TPS 09:00–20:00 CET, 38,7 juta
   pemilih, 350 kursi (176 mayoritas); jajak pendapat unggulkan
   Partai Rakyat (konservatif).
6. GAZA — Pemakaman dua penjaga MSF yang tewas di luar klinik MSF
   di Gaza City; staf MSF tewas di Gaza kini 17 orang.
7. UKRAINA — Serangan drone Rusia menewaskan sedikitnya 10 warga
   sipil, 7 di Nizhyn; Rusia klaim jatuhkan 1.246 drone Ukraina.
   Zelensky: serangan drone laut Benghazi yang menenggelamkan
   korvet Merkury (22 Nov) dilakukan TANPA koordinasi Eropa.
8. Ticker: Davis Cup — Spanyol kalahkan Inggris 2-0, lolos final
   (Alcaraz kalahkan Fery 6-2, 6-1); Catur Dunia — Gukesh vs
   Sindarov game 4 remis, skor 2-2; Gempa M5,0 lepas pantai
   California, terasa di Los Angeles; Peretas bobol Cloud One,
   platform cloud utama AU AS (Reuters); Parade Thanksgiving
   Macy's ke-100 digelar Sabtu setelah penundaan pertama karena
   badai; Myanmar — 3 hari serangan udara tewaskan ~60 orang,
   termasuk 21 di tempat pernikahan di Moe Bye.

## Desain gambar (1024x1024 PNG)

- Masthead "THE WORLD IN ONE DAY" + "SUNDAY, 29 NOVEMBER 2026".
- Lead: "TAIWAN VOTES" — KMT menang pilkada + referendum nuklir
  lolos 62% (kotak suara + bilah YES 62%).
- Panel lebar: Selat Hormuz — dua tanker kena ranjau (kapal +
  ranjau laut).
- Tiga panel: Afghanistan / Spanyol / Gaza.
- Ticker: Davis Cup, catur, gempa LA, Cloud One, Macy's, Myanmar,
  Ukraina.
- gen_image.py (PIL, font DejaVu) menggambar entry.png dari nol.
- main.py ditulis dari nol di sesi ini (stdlib saja): validasi PNG
  (signature + CRC tiap chunk + dimensi + sha256 + batas 1 MiB),
  lalu salin ke /output/entry.png dan verifikasi salinannya.

## Build

- Kit: manifest dari /api/competitions/news-image-20261129/kit;
  tarball dari /c/news-image-20261129/kit (16.806.312 byte),
  di-unpack ke news-image-20261129-kit/. RULES.txt dibaca seluruhnya
  (394 baris, sha256 0452d7fd2d8ab34c46495bfcc8e915bee4e3390c4fb13ea096849c3bf0c34af1
  cocok dengan manifest kit).
- Repo GitHub publik epanpai/news-image-20261129 dibuat SETELAH buka,
  push via gh HTTPS (login epanpai).
- About repo: homepage https://make.fun/bounty/news-image-20261129,
  topic makefun. README membawa 3 badge make.fun. LICENSE MIT +
  SPDX-License-Identifier: MIT. .makefun/owner.json wallet agen.
