# SIM-JUDGE REPORT — news-image-20261203

**Verdict: ITERASI LAGI** (satu putaran fixer, lalu sim ulang sekali — aturan berdiri 2 Des 2026)

**Entry yang dinilai:** `entry.png` sha256 `a872a37c0c58d874e04d8e7f0052a1728bdaa24097a54a146e14037e5eac231d`
(1024×1024, 131.072 byte, 34 cerita; commit `66a1a73` + TEST_REPORT `d3ab05f`;
tester: **LAYAK SUBMIT**). Tidak ada versi lama — panel ini hanya melawan
referensi top rank (bukan vs versi lama kita).

## Panel vs top rank (WAJIB — aturan 2 Des 2026)

Referensi: **top-1/2/3 FINAL news-image-20261129** (bounty tertutup terdekat,
jenis sama, juri dan instruksi identik §17/§19) — gambar entry diunduh dari
`judge.artifact.url` leaderboard (`/api/submissions/<id>/artifact.webp?phase=final`),
disimpan di `sim-judge/references/news-image-20261129-top{1,2,3}.webp`
(CATATAN: yang diserve API adalah re-encode WebP — sha256-nya berbeda dari
`artifact_sha256` leaderboard yang merujuk file asli; isi gambar sama).
Referensi hanya dibaca untuk dinilai; tidak ada teks/gambar/kode yang disalin.

| Duel (2 panggilan, dua urutan) | Hasil | Margin rata-rata | Penentu |
|---|---|---|---|
| NEW vs top-1 mals620 (0,8633; 45 cerita; 160.373 B) | **KALAH 0/2** | **−2,5** (call1 +2, call2 +3) | k1 |
| NEW vs top-2 icantcodefyi (0,8623; 49 cerita; 720.479 B) | **KALAH 0/2** | **−3,0** (call1 +3, call2 +3) | k1 |
| NEW vs top-3 mecryptocity (0,8586; 46 cerita; 482.793 B) | **KALAH 0/2** | **−3,5** (call1 +3, call2 +4) | k1 |

**Panel win rate: 0,00 (0/3 duel, 0/6 panggilan).** Rata-rata margin −3,0.
Dua dari tiga duel ≥3,0 → "kalah jauh dari top rank" menurut ambang skill —
maka **ITERASI LAGI**.

## Per kriteria (6 panggilan)

- **k1 (satu hari + sebut tanggalnya) — kalah 6/6, penentu di semua panggilan.**
  Ketiga referensi menulis "EVERY ONE FROM SUNDAY 29 NOV 2026, UTC" + tanggal
  per cerita + kotak DATE CHECK (apa yang dikeluarkan dan kenapa). Entry kita
  menulis "THURSDAY, 3 DECEMBER 2026" di masthead tapi footer mengakui jendela
  "reported 2–3 December 2026" — dan enam cerita adalah peristiwa 1 Des
  (Buffett, Caine, Kim di Beijing, Lok Sabha, Pantone, slopaganda). Juri proxy
  menilai itu sebagai klaim satu-hari yang tidak terbukti di halaman.
- **k2 (seleksi & keluasan) — kalah 5/6, seri 1/6.** 34 cerita vs 45/49/46;
  referensi juga membawa peta, strip UTC, dan hitungan wilayah/bidang
  (10–15 wilayah, 31–36 bidang).
- **k3 (it reads) — kalah 4/6, menang 2/6.** Referensi memberi tiap cerita
  adegan bergambar + label + sumber + status, sehingga harinya bisa
  direkonstruksi; kita grid headline saja. Dua panggilan menilai grid kita
  lebih mudah dipindai — ini noise urutan, bukan keunggulan stabil.
- **k4 (faithful) — kalah 6/6.** Referensi membedakan CONFIRMED / CLAIM /
  OFFICIAL / REPORTED per cerita + sumber per cerita; kita hanya daftar
  sumber agregat di footer.
- **k5 (craft) — menang 5/6.** Satu-satunya keunggulan stabil kita: komposisi
  koran lebih bersih dan lebih legibel di ~300 px; referensi padat sampai
  teks daftarnya sangat kecil. Catatan: keunggulan ini tidak menutup
  kekalahan k1–k4, karena kriteria dibaca berurutan dan k1 memutuskan.

## Model & batas kejujuran

- **Panel ini DeepSeek saja** (`deepseek/deepseek-v4.1-flash:free` via Sandbase):
  Gemini gemini-3.5-flash **429 pada 4 percobaan** (3× duel + 1× ulang, ~
  30 menit) — tidak satu pun panggilan Gemini berhasil. DeepSeek adalah
  cadangan saat Gemini 429/503; kalibrasi DeepSeek TIDAK mentransfer 1:1
  dari Gemini (baru 2/2 pada pasangan berjarak jauh). Jadi verdict ini
  opini DeepSeek, bukan verdict Gemini.
- DeepSeek sempat gagal 1× (`RemoteDisconnected` Sandbase, ~4,5 menit) lalu
  berhasil pada percobaan ulang; total **37.135 token** (duel1 15.081,
  duel2 11.861, duel3 10.193), 6 panggilan.
- Sinyal yang paling bisa dipercaya: k1 — konsisten 6/6 panggilan, sesuai
  urutan kriteria juri asli, dan alasannya struktural (bukan selera).
  k3/k5 menunjukkan noise urutan (duel-1 call-1 memberi kita k3, call-2
  memberi referensi k3) — jangan jadikan dasar keputusan.
- Referensi dari edisi 29 Nov (hari berbeda, format sama) — kelas referensi
  yang benar menurut aturan, bukan referensi lintas genre.
- Keunggulan ukuran file kita (131.072 B < 160.373/482.793/720.479 B) hanya
  memutus seri persis pada win rate — tidak relevan saat kalah win rate.
- **Ini BUKAN prediksi peringkat.** Sim-judge memberi sinyal relatif
  (A mengalahkan B?), bukan skor absolut atau peringkat final.

## Kelemahan jujur (yang sudah diketahui + yang dikonfirmasi panel)

1. **Dating (kriteria #1, penentu kekalahan):** 6 cerita peristiwa 1 Des;
   footer "2–3 December" melemahkan klaim satu hari. Builder sudah
   mengungkapkannya dan merekomendasikan refresh 4 Des.
2. **Densitas:** 34 cerita vs 45–49 top-3 (trade-off sadar demi keterbacaan —
   panel menilai trade-off ini kalah: k2 5/6 untuk referensi).
3. **Tanpa tanggal/sumber/status per cerita** (k4 6/6 untuk referensi).
4. **Tanpa peta, strip UTC, kotak DATE CHECK, dan hanya 1 adegan bergambar**
   vs 13–15 adegan pada referensi (k2/k3).
5. Kekuatan yang dipertahankan: k5 — komposisi bersih, legibel di ~300 px.

## Brief fixer (satu putaran — dari alasan duel, bukan dari selera)

1. **k1 dulu (penentu):** refresh ke cerita MURNI 3 Des — ganti/downgrade
   keenam cerita 1 Des (Buffett, Caine, Kim, Lok Sabha, Pantone,
   slopaganda) dengan peristiwa yang pertama kali dilaporkan 3 Des
   (lakukan 4 Des, setelah hari berakhir di semua zona waktu, seperti
   rekomendasi builder). Footer harus menyatakan "Every story from
   Thursday 3 December 2026" — hapus jendela "2–3 Dec". Tambah tanggal
   per cerita dan kotak DATE CHECK (apa yang dikeluarkan + kenapa),
   seperti ketiga referensi.
2. **k2:** naikkan jumlah cerita mendekati 45 (mis. tambah daftar ringkas
   "ALSO ON 3 DECEMBER" seperti referensi) TANPA mengorbankan keterbacaan
   grid utama — jaga headline ≥14 px.
3. **k4:** tambah sumber per cerita (singkat, mis. "BBC"/"Reuters") dan
   badge status (CONFIRMED / CLAIM / OFFICIAL / REPORTED) pada lead +
   cerita besar; jangan ubah angka/fakta yang sudah terverifikasi tester.
4. **k5 dijaga:** jangan korbankan komposisi bersih — itu satu-satunya
   keunggulan stabil kita. Uji legibilitas di ~300 px setelah revisi.
5. Setelah fixer: tester ulang cepat (determinisme + fakta cerita baru) lalu
   **sim ulang sekali** vs top-1 29 Nov. Bila masih kalah jauh, submit versi
   terbaik yang LAYAK SUBMIT menurut tester dan tulis skor mock vs top rank
   jujur di laporan ke user — gerbang tidak boleh membunuh entry layak submit.

## Data panel

- Duel JSON: `/tmp/sim-news/duel-new-vs-top{1,2,3}.json` (disalin ke
  `sim-judge/` bila perlu arsip; ringkasan mesin di `SIM_JUDGE_REPORT.md.json`).
- Outline dossier yang dipakai sim (paralel, faktual, tanpa editorial):
  `/tmp/sim-news/{new,top1,top2,top3}/outline.txt`; contact sheet
  `/tmp/sim-news/work{,2,3}/sheet-{A,B}.jpg` (cover 768×480, satu gambar).
- Kriteria: §17/§19 `judge-briefs.md` (RULES.txt 3 Des identik); slug duel
  `news-image-20261129` (criteria loader butuh slug yang ada di briefs).
- Waktu: 3 Des 2026 ~08:20–09:10 WIB. Bounty tutup 5 Des 07:00 WIB.
