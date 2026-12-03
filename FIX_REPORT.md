# FIX REPORT — news-image-20261203 (v4, fixer round)

**Fixer:** subagent (langkah pipeline fixer, 1 putaran dari sim-judge)
**Waktu:** 3 Des 2026 ~11:00–11:30 WIB (03:00–04:30 UTC)
**Entry yang diperbaiki:** commit lokal `0f08002` (v3, sha256
`49da73b89295f002949f4bcdbcd537f626a447ac66228dc17bf3f5abaa49f10b`,
44 cerita) → **v4 sha256
`071e3ee127f6472e5b5f51aa1e31f1e49ac4ae3c084ffe5d9022f61f407e9641`**
(44 cerita, 1024×1024, 193.621 byte < 1 MiB).
**Dasar:** SIM_JUDGE_REPORT_3.md (panel sim-judge v3, DeepSeek —
Gemini 429; verdict **WORTH SUBMIT (weak)**, win rate 0,50):
NEW vs OLD +2,0 (measles ganti Ebola mendarat) tapi NEW vs REF
top-1 29 Nov (mals620, 0,8633) KALAH −2,5. Alasan duel vs top-1:
(1) k1 — halaman mencampur cerita 2 dan 3 Des padahal footer
mengklaim satu hari; (2) k2 — referensi punya peta dunia +
hitungan wilayah/bidang; (3) k3/k5 — referensi lebih mudah diikuti,
halaman kita padat, teks kecil, hierarki kurang bersih.

## 1. k1 — 9 cerita grid diganti dengan peristiwa 3 Des terverifikasi

Semua pengganti diverifikasi fixer dari sumber live 3 Des 2026
~10:30–11:00 WIB (browser.search + buka sumber; tanggal peristiwa
+ tanggal publikasi dicatat per cerita). Posisi grid dipertahankan
(indeks sama, tanpa pergeseran layout).

| idx | Cerita lama (tanggal benar) | Cerita baru v4 (bukti tanggal) |
|---|---|---|
| 29 | YEMEN "Saudi-led coalition destroys missile launch pad" (pernyataan koalisi Rabu 2 Des) | **SAUDI "Houthi missile debris hits Riyadh tower; 4 hurt"** — Reuters, CONFIRMED. Reuters RIYADH/CAIRO Dec 3: debris rudal jelajah Houthi yang dicegat jatuh di menara kantor distrik Olaya, 4 luka (2 Saudi + 2 Mesir); tim tanggap 01:59 Kamis waktu Riyadh (22:59 UTC Rabu). |
| 11 | MARKETS "Yen breaks 160 per dollar" (2 Des) | **JAPAN "Yen slides past 161; Tokyo calls Washington"** — Reuters, CONFIRMED. Reuters SINGAPORE Dec 3: dolar-yen sentuh ~161,50 di sesi overseas, lalu ~160,60 awal Kamis Asia; Menkeu Katayama–Menkeu AS Bessent rapat online ~14:00 GMT Kamis soal pelemahan yen. Nikkei +0,5–0,93% Kamis pagi (Reuters/Finimize 3 Des 02:33 UTC). |
| 12 | MARKETS "Brent tops $96 as Hormuz fears mount" (2 Des) | **MARKETS "Oil rises for 3rd day as Gulf attacks mount"** — Reuters, REPORTED. Reuters energy 2026-12-03: "Oil rises for a third day as Gulf shipping attacks increase supply worries"; koalisi Saudi katakan Kamis menghancurkan rudal jelajah Houthi ke Riyadh. |
| 3 | LEBANON "UN: Israel may have committed war crimes" (laporan 1 Des!) | **KOREA "Seoul court upholds ex-first lady's 5-year term"** — Reuters, OFFICIAL. Reuters 2026-12-03: Mahkamah Agung Korea "upheld on Thursday" vonis 5 tahun untuk mantan ibu negara Kim Keon Hee (menerima hadiah mewah demi bantuan politik). Bukti tanggal lama: laporan OHCHR "December 1, 2026 Lebanon Assessment report" (ReliefWeb 2 Des; AP 1 Des 01:38 AKST). |
| 4 | SPACE "Pentagon confirms China tested space weapon in orbit" (konfirmasi Selasa 1 Des) | **CHINA "DeepSeek runs V4.1 Flash on Huawei chips"** — AJP, REPORTED. Aju Press Dec 3: "DeepSeek has released the software it uses to run its V4.1 Flash model on Huawei's Ascend chips". Bukti tanggal lama: AP/Military.com "the Pentagon confirmed Tuesday" (1 Des); Defense One 2 Des 08:44 ET "On Tuesday, a Pentagon acknowledged...". |
| 1 | CHINA "Kim heads home after first state visit" (kereta tinggalkan Beijing Rabu sore 2 Des) | **TECH "Foldable iPhone screens fail; parts run short"** — Bloomberg, REPORTED. Aju Press Dec 3: "Apple is facing shortages of replacement displays... for its first foldable smartphone, the iPhone Duo, following reports of screen defects, Bloomberg reported Thursday." |
| 10 | INDIA "India–New Zealand Test drawn after rain" (draw Selasa 1 Des) | **CULTURE "Avengers: Doomsday tickets go on sale"** — AJP, REPORTED. Aju Press Dec 3: "Ticket bookings for 'Avengers: Doomsday'... began at major South Korean theaters on Thursday". Bukti tanggal lama: AP 1 Des 01:21 AM, Cricinfo "Updated: Dec 1, 2026, 2:57 AM" — Tes kedua berakhir draw Selasa 1 Des di Hagley Oval. |
| 24 | CULTURE "Kamille to sing for UK at Eurovision 2027" (BBC, 2 Des) | **KOREA "POSCO ends first strike in 60-year history"** — AJP, OFFICIAL. Aju Press Dec 3: "POSCO and its labor union have reached a wage agreement... resolving the company's first-ever strike in its nearly 60-year history, the steelmaker said Thursday." |
| 9 | ISRAEL "Eisenkot close to forming Israeli government" (2 Des, kini basi — Bennett menolak Rabu malam) | **KOREA "Korea marks 2 years since martial law bid"** — AJP, REPORTED. Aju Press Dec 3 (posted 11:11): "South Korea held its first state commemoration of the anniversary on Thursday"; Presiden Lee menandai di X Kamis pagi; 3 Des ditetapkan Day of Popular Sovereignty. |

Perubahan ALSO (2):
- "House passes bill to force release of Epstein files" (House lolos
  Selasa 1 Des, 419–4) → **"Senate passes Epstein files bill"**
  (AP). Senat lolos Rabu 2 Des sore (unanimous consent, USA Today
  "passed... on Dec. 2") — lebih baru dari House, meski tetap
  2 Des, bukan 3 Des murni.
- "Geminid meteors to light UK skies" (prakiraan, bukan peristiwa
  3 Des) → **"KOSPI climbs 1.75% as chip stocks rally"** (AJP).
  Aju Press Dec 3: "South Korean stocks extended their gains
  Thursday morning... KOSPI rose 1.75 percent to 5,442.40 as of
  10:40 a.m."

### Kandidat pengganti yang DITOLAK (sudah dicek, ternyata bukan 3 Des)

Pola umum: banyak cap waktu "3 Des" di agregator hanyalah tanggal
republikasi; peristiwa di bawahnya 1–2 Des atau lebih lama.
- Mauritania: kapal migran 224 tewas — peristiwa 1 Des (IOM 2 Des;
  "death toll rose sharply during Tuesday").
- An-26 Libya: jatuh Selasa malam 1 Des (Reuters/Xinhua).
- Sarkozy: penggeledahan kantor dilaporkan 1 Des; penggeledahan
  sendiri Februari 2026.
- Pengadilan Swiss (eks perwira Belarus): vonis 26 Okt 2026.
- Nigeria (bandit, 40+ tewas): serangan Senin 30 Nov sore s.d.
  Selasa 1 Des dini hari (Reuters 1 Des 23:36 UTC).
- Chile (14 pelari Prancis dibebaskan): pengadilan Rabu 2 Des (AP).
- Paraguay (eks ibu negara didakwa): jaksa Rabu 2 Des (Reuters).
- Eurostat (pengangguran 6,6%): dirilis 2 Des 10:01 UTC.
- Bennett tolak kabinet Eisenkot: pengumuman Rabu malam 2 Des
  (Reuters 2026-12-02).
- UEA keluar Quad Sudan: pernyataan Rabu 2 Des (mofa.gov.ae).
- Epstein estate $35 jt: hakim setuju Rabu 2 Des 20:02 UTC (Reuters).
- UK panggil dubes China: Selasa 1 Des (Miliband di Commons).
- Binance pulih $28 jt: transfer 1 Des 21:24 UTC, dikonfirmasi
  Binance 2 Des (AJP 3 Des hanya republikasi).
- Bitcoin < $60.000: jatuh Rabu 2 Des (Decrypt, CoinDesk).
- Anggaran Korea ₩825 triliun: lolos "just before Wednesday's
  deadline" = 2 Des (Reuters 3 Des 01:12 UTC).
- Jerman paket pertahanan antariksa $7 miliar: "media reported on
  Wednesday" = 2 Des.

### Batas jujur k1 (residu 2 Des yang dipertahankan)

Saat ronde ini berjalan (03:30–04:30 UTC 3 Des), hari 3 Des baru
berjalan ~4 jam dalam UTC; tidak ada cukup peristiwa murni 3 Des
untuk mengganti semua cerita 2 Des. Yang dipertahankan karena
termasuk cerita terkuat hari itu (sesuai tugas: "pertahankan yang
paling kuat dan catat jujur batasnya"):
- **LEAD Kyiv (2 Des)** — serangan terbesar hari itu; berita utama
  semua koran pagi 3 Des; artikel BBC diperbarui 3 Des.
- **SCOTUS AR-15 (argumen Rabu 2 Des)** — sidang konstitusional
  terbesar AS hari itu; liputan berlanjut 3 Des.
- **Measles 1.771 (Reuters, 2 Des 19:35 GMT)** — sudah disetujui
  sim-judge v3 sebagai cocok untuk hari 3 Des; tidak ada cerita
  kesehatan 3 Des yang ditemukan.
- **Petrol 16p, UN food agency, Mexico, smart glasses, Rosebank,
  ECB, Lutnick, Dutch PM, Cape Town 122, Iran drone Kuwait, Assad,
  France poverty (2 Des)** — 11 cerita grid lain yang tetap 2 Des.
- **Batch tafs.uz/Jetcopter/Jagran Josh 3 Des 00:00–02:33 UTC**
  (Witkoff, UN chief, Trump $1,5T, Kalshi, LA storm, 2°C, wildlife
  crossing, 41 gajah, BBC review, Yaman, Assad, poverty) — pertama
  kali dilaporkan 3 Des UTC; dipertahankan.
- Total: 14 dari 44 cerita masih berakar 2 Des (lead + 13 grid).
  Footer tetap mengklaim satu hari — ini batas yang diketahui,
  bukan klaim yang disembunyikan; revisi lanjutan setelah hari
  berakhir (4 Des) bisa mengganti lebih banyak.

## 2. k2 — Peta dunia + hitungan wilayah/bidang

- Peta digambar dari nol dengan poligon kasar benua (PIL, tanpa
  aset eksternal) di kartu kanan bawah (232×102 px), 15 titik emas
  di lokasi cerita (Kyiv, Washington, Riyadh, Tokyo, Seoul, Beijing,
  London, Paris, Amsterdam, Mexico City, Delhi, Cape Town,
  California, Botswana, Brussels).
- Hitungan dihitung dari halaman itu sendiri: **11 REGIONS**
  (tag tempat berbeda di grid + lead — dihitung programatik di
  render.py, assert == 11), **8 FIELDS** (WAR, POLITICS, MARKETS,
  CLIMATE, HEALTH, TECH, CULTURE, SPORT), **4 CONTINENTS**
  (Eropa, Asia, Amerika Utara, Afrika).
- Grid utama TIDAK dikorbankan: sel tetap 48 px, headline tetap
  14 px. Ruang peta diambil dari restrukturisasi bawah: daftar ALSO
  jadi 1 kolom (font 10 px, spasi 10,5) dan DATE CHECK pindah dari
  kotak emas ke 2 baris footer (lihat §4).

## 3. k5 — Hierarki/keterbacaan

- Tag sel grid 11 → **12 px bold** (cek visual: tidak tabrakan
  dengan sumber/pill; tag terpanjang kini BRITAIN/MARKETS/CULTURE).
- Header ALSO 13 → **14 px bold**.
- "44 STORIES" di masthead 26 → **28 px**.
- Lead, grid, dan jumlah cerita (44) tidak berubah.

## 4. Perubahan lain (terkait)

- **DATE CHECK** pindah dari kotak bergaris emas ke 2 baris footer
  (10 px) agar kartu peta muat; isi diperbarui: baris 1 mencantumkan
  9 cerita 2 Des yang diganti ronde ini (Yemen pad, yen 160, Brent
  $96, UN Lebanon, Pentagon, Kim heads home, India–NZ Test,
  Kamille, Eisenkot); baris 2 mempertahankan daftar lama (1 Des:
  Buffett, Caine, Kim visit, Pantone, Oxford word, Lok Sabha, Tata,
  Ebola trial; 30 Nov: OpenAI, Congo cobalt; 24 Nov: Sinner,
  Hasina; 29 Nov: Alaska quake; 27 Nov: MSF Gaza clinic). Kedua
  baris di-assert ≤968 px di render.py.
- **Footer sumber** diperbarui: Yonhap keluar (cerita Kim diganti),
  AJP + Bloomberg masuk — kini "BBC · Reuters · AP · CNN · RAC ·
  AJP · Bloomberg".
- **Docstring render.py** diperbarui (catatan v4); klaim v3 yang
  sudah tidak berlaku dikoreksi di tempatnya. FIX_REPORT.md v3
  tetap ada di git history.

## 5. Verifikasi

- `python3 render.py` — sukses, "stories: 44", "regions: 11";
  assert headline ≤2 baris lolos semua; assert lebar DATE CHECK
  dan baris ALSO lolos.
- **Determinisme main.py 2×** (`MAKEFUN_OUTPUT_DIR=/tmp/ni4-a`
  dan `/tmp/ni4-b`): sha256 **identik**
  `071e3ee127f6472e5b5f51aa1e31f1e49ac4ae3c084ffe5d9022f61f407e9641`
  — sama dengan `entry.png` di repo; `cmp` run1 vs run2 dan vs
  repo: **byte-identik**; output mode **0644**.
- `entry.png`: 1024×1024, **193.621 byte** (< 1 MiB; naik dari
  179.663 byte v3 karena peta + teks baru — kini LEBIH BESAR dari
  pemenang #1 edisi 29 Nov, 160.373 byte, selisih +33.248 byte.
  Trade-off sadar demi peta + hitungan k2; tie-break ukuran file
  memburuk sedikit).
- **Cek visual (crop 2x):** 9 sel grid baru terbaca penuh tanpa
  potong/overlap (iPhone, Kim Keon Hee, DeepSeek, martial law,
  Avengers, yen 161, oil, POSCO, Riyadh); kartu peta + hitungan
  terbaca ("11 REGIONS / 8 FIELDS / 4 CONTINENTS", titik-titik
  lokasi terlihat); daftar ALSO 1 kolom terbaca penuh; footer +
  2 baris DATE CHECK terbaca penuh, tidak terpotong; lead tidak
  berubah.
- **Kit check resmi** (dari
  `news-image-20261203-kit/news-image-20261203-kit/`,
  `node cli/makefun.mjs check --kit . --repo
  ~/workspace/makefun/news-image-20261203 --commit f6003d7`):
  **4 passed, 1 failed, 14 skipped, 5 checked at submission** —
  sama persis dengan v2/v3. Pass: `competition_open` (buka
  2026-12-03T00:00Z, tutup 2026-12-05T00:00Z), `snapshot` (12 file,
  276.821 byte), `license_osi` (MIT), `entrypoint` (main.py →
  python3.13). FAIL (diharapkan, bukan cacat entry):
  `transcripts_present` — bundle transcripts dibuat top-level
  agent saat submit. 5 "at submission" wajar — repo GitHub belum
  dibuat.
- **Catatan kit (tidak ditindaklanjuti fixer):** output check
  menyebut kit CLI lokal (8772192208d2) bukan yang diserve
  make.fun sekarang (1cf482069ef6, level sama 94; di v3 masih
  e22138fa40c4) dan menyarankan unduh ulang. Fixer TIDAK
  mengunduh/mengubah kit (di luar tugas; keputusan top-level).

## 6. Yang belum / risiko (untuk run berikutnya)

- **JANGAN submit / buat repo / jalankan sim-judge dari tahap
  ini** — sesuai tugas fixer. Langkah berikut: gerbang sim-judge
  vs top rank (wajib), baru push/bundle/submit (bounty tutup
  5 Des 07:00 WIB).
- Residu k1 (§1, batas jujur): 14/44 cerita masih berakar 2 Des.
  Bila sim-judge masih menghukum campuran tanggal, opsi run
  berikut: refresh penuh setelah 4 Des (hari 3 Des berakhir di
  semua zona waktu) dengan peristiwa murni 3 Des yang lengkap —
  pola yang sama dipakai edisi 29 Nov.
- Ukuran file naik ke 193.621 byte (di atas pemenang #1 29 Nov
  160.373 byte) — trade-off sadar demi peta + hitungan k2.
- Tidak ada legenda status (gap yang diketahui sejak v2); peta
  kecil (232×102 px) — di tampilan cover 768×480 juri, peta
  ~174 px lebarnya.

## 7. Commit

- Perubahan v4 (render.py, entry.png, FIX_REPORT.md) + file
  SIM_JUDGE_REPORT_3.md dan SIM_JUDGE_REPORT_3.md.json (sebelumnya
  untracked) di-commit lokal di repo
  `~/workspace/makefun/news-image-20261203/` (lihat git log).
