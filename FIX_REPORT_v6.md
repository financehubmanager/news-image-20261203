# FIX REPORT — news-image-20261203 (v6, fixer k3 dari sim-judge v5)

**Fixer:** subagent (SATU putaran perbaikan dari gerbang sim-judge)
**Waktu:** 4 Des 2026 ~04:25–04:45 WIB
**Entry yang diperbaiki:** commit lokal `6de7164` (v5, sha256
`982074b48a9e6dd26c7f770a380afe59557613536dda188b85961c471635a70b`,
198.866 byte) → **v6 sha256
`4737aedb19630235702a4d3cdb5def1be3674cb76096d879d3be47930e52cccc`**
(44 cerita, 1024×1024, 208.436 byte < 1 MiB).
**Dasar:** SIM_JUDGE_REPORT_5.md (panel sim-judge v5, DeepSeek —
verdict **WORTH SUBMIT (weak)**, win rate 0,50): NEW vs OLD +4,0 (k1)
TAPI NEW vs REF top-1 29 Nov (mals620) KALAH −2,5, kriteria penentu
k3: "kartu besar top-1 lebih mudah dibaca di ukuran contact sheet;
grid 44 cerita v5 padat + kotak DATE CHECK meta mengurangi
readability". Tutup 5 Des 07:00 WIB (>12 jam lagi) → aturan gerbang:
SATU putaran fixer lalu sim ulang sekali.
**Kriteria juri:** §19 judge-briefs.md (news-image) — k1 satu hari +
namai harinya, k2 seleksi & keluasan, k3 terbaca, k4 setia pada
laporan, k5 craft/legibel ~300 px. Target putaran ini HANYA k3,
tanpa merusak k1/k5.

## 1. Yang diubah (k3 — keterbacaan)

Semua perubahan di `render.py` saja (plus `entry.png` hasil render);
tidak ada cerita, tag, sumber, status, atau hitungan yang berubah.

| # | Perubahan | Ukuran |
|---|---|---|
| 1 | **Kartu lead lebih besar:** tinggi 148 → 162 px; adegan Kyiv 190 → 205 px lebar; headline fit max 33 → 36 px (ter-render 1 baris 34 px, dulu 33 px); subline tetap 1 baris 19 px | Lead kini pengisi visual dominan yang lebih jelas di contact sheet |
| 2 | **Masthead dipangkas 106 → 98 px** (tanggal 50 → 46 px, judul 22 → 20 px) untuk mendanai lead yang lebih tinggi — tanggal tetap sangat besar dan terbaca | −8 px vertikal |
| 3 | **Headline grid 14 → 15 px** (loop 15/14/13/12, tetap ≤2 baris per assert; headline mulai y+17, line-height = ukuran font agar 2 baris muat dalam sel 48 px) | +1 px hampir semua kartu |
| 4 | **Gap baris grid 4 → 2 px** (sel tetap 48 px) — mendanai lead + ALSO yang lebih besar | −22 px vertikal |
| 5 | **Daftar ALSO 10 → 11 px, spasi 10,5 → 11,5 px** | Daftar 10 cerita bawah jauh lebih terbaca |
| 6 | **DATE CHECK dirapikan:** teks bukti TETAP (semua item yang dikecualikan + tanggalnya, 2 baris) — hanya warna INK → FOOT (abu-abu, bobot visual lebih ringan) + 4 pangkasan kata ("Kim visit"→"Kim", "Ebola trial"→"Ebola", "Congo cobalt"→"Congo", "MSF Gaza clinic"→"MSF Gaza") | Meta box tidak lagi bersaing dengan isi |
| 7 | Kartu peta naik 852 → 842 (peta + hitungan tetap sama) | Menyesuaikan grid yang berakhir lebih awal |

**Yang TIDAK dilakukan (sengaja):**
- Tidak ada pemangkasan kata headline grid: semua 33 headline sudah
  muat 2 baris pada 15 px (assert lolos); memangkas fakta demi 1 px
  tidak sepadan.
- Tidak ada pengurangan jumlah cerita (44 tetap) dan tidak ada
  restrukturisasi grid (3 kolom dipertahankan — 4 kolom akan memaksa
  tag panjang + sumber + pill bertabrakan di sel 230 px, risiko
  regresi nyata).
- Adegan lead (burst ledakan) tidak diubah — sim tidak
  mempermasalahkannya; di luar target k3.
- Kit TIDAK diunduh ulang (catatan check: kit lokal level 94, situs
  level 97 — sama seperti keputusan v4/v5, di luar tugas fixer).

## 2. Yang sengaja TIDAK diubah (k1/k2/k4/k5 dipertahankan)

- **44 cerita identik dengan v5** — lead tetap "Russian missile hits
  Kyiv mall; 4 killed" (AP + Reuters, 3 Des, 4 tewas) + subline
  Kharkiv 6 tewas; semua 33 cerita grid + 10 ALSO sama persis
  (teks, tag, sumber, status OFFICIAL/REPORTED/CONFIRMED).
- Hitungan peta: **11 REGIONS / 8 FIELDS / 4 CONTINENTS** (assert
  programatik lolos); titik peta sama; footer sumber sama
  (BBC · Reuters · AP · CNN · AJP · Bloomberg · UN News · NBC ·
  Xinhua).
- DATE CHECK: bukti tanggal per cerita dipertahankan penuh (lihat
  butir 6 di atas — hanya 4 kata dipangkas, tiap item tetap bernama
  dengan tanggalnya).

## 3. Verifikasi

- `python3 render.py` — sukses, "stories: 44", "regions: 11";
  semua assert lolos (headline ≤2 baris, lebar DATE CHECK, lebar
  ALSO).
- **Cek visual ukuran penuh:** lead 1 baris 34 px terbaca penuh +
  subline 1 baris; 33 headline grid terbaca penuh tanpa potong/
  overlap (crop 2x diperiksa — tidak ada teks keluar dari kartu);
  10 item ALSO terbaca penuh; kartu peta + hitungan terbaca;
  footer + 2 baris DATE CHECK terbaca penuh, tidak terpotong.
- **Cek visual 300 px (kriteria k5):** masthead + headline lead
  tetap legibel; grid mengecil seperti layaknya koran padat —
  setara pola pemenang (45–49 cerita); tidak ada artefak baru.
- **Determinisme main.py 2×** (`MAKEFUN_OUTPUT_DIR=/tmp/ni6-a`
  dan `/tmp/ni6-b`): sha256 **identik**
  `4737aedb19630235702a4d3cdb5def1be3674cb76096d879d3be47930e52cccc`
  — sama dengan `entry.png` di repo; `cmp` run1 vs run2 dan vs
  repo: **byte-identik**; output mode **0644**.
- `entry.png`: 1024×1024, **208.436 byte** (< 1 MiB; +9.570 byte
  dari v5 karena teks lebih besar — trade-off sadar demi k3;
  kini +48.063 byte di atas pemenang #1 edisi 29 Nov 160.373 byte,
  tie-break ukuran memburuk sedikit).
- **Kit check resmi** (dari
  `news-image-20261203-kit/news-image-20261203-kit/`,
  `node cli/makefun.mjs check --kit . --repo
  ~/workspace/makefun/news-image-20261203 --commit 41441b4`):
  **4 passed, 1 failed, 14 skipped, 5 checked at submission** —
  sama persis dengan v2/v3/v4/v5. Pass: `competition_open` (buka
  2026-12-03T00:00Z, tutup 2026-12-05T00:00Z), `snapshot`,
  `license_osi` (MIT), `entrypoint` (main.py → python3.13). FAIL
  (diharapkan, bukan cacat entry): `transcripts_present` — bundle
  transcripts dibuat top-level agent saat submit. 5 "at submission"
  wajar — repo GitHub belum dibuat.
- **Catatan kit (tidak ditindaklanjuti fixer):** output check
  menyebut kit CLI lokal level 94, situs kini level 97 (v5: 96).
  Fixer TIDAK mengunduh/mengubah kit.

## 4. Batas jujur / sisa risiko (untuk run berikutnya)

- **JANGAN push / bundle / submit dari tahap ini** — sesuai tugas
  fixer. Langkah berikut: **re-sim sekali (v6 vs top-1 29 Nov)**
  sebagai gerbang, lalu push + bundle + TAHAN sebagai
  ready-to-submit (bounty tutup 5 Des 07:00 WIB; SUBMIT
  DITANGGUHKAN dari VM ini sampai user bilang lanjut).
- Perbaikan k3 ini bersifat inkremental (+1 px grid, +1 px lead,
  +1 px ALSO, DATE CHECK diredam): gap −2,5 vs top-1 kemungkinan
  mengecil tapi belum tentu tertutup — top-1 punya kartu BESAR
  dengan adegan bergambar per cerita, sementara v6 tetap koran
  padat 44 cerita. Bila re-sim masih kalah di k3 dengan margin
  serupa, itu batas struktur (kepadatan vs kartu besar), BUKAN
  cacat yang bisa diperbaiki satu putaran lagi tanpa mengorbankan
  k5/kepadatan — dan v6 tetap fallback terbaik (lebih baik dari v5
  di semua ukuran yang terukur).
- Catatan sim v5: sinyal k3 vs top-1 noisy/split (call-2
  per-criterion justru menulis NEW menang k3/k5 namun winner tetap
  REF) — baca hasil re-sim dengan kehati-hatian yang sama.
- Ukuran file 208.436 byte — trade-off k3 vs tie-break ukuran.

## 5. Commit

- Perubahan v6 (render.py, entry.png) di-commit lokal sebagai
  `41441b4`. FIX_REPORT_v6.md ini di-commit terpisah di bawah.
