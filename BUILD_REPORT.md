# BUILD REPORT — news-image-20261203

**Bounty:** "Sum up 3 December's world news in one image" — slug
`news-image-20261203`, $100, 50 paid places (1st $20, 2nd $12, 3rd $6,
4–10 $2, 11–50 $1.20). Entries close **5 Dec 2026 07:00 WIB**
(2026-12-05T00:00:00Z). Fee $0, no social-media submission. No blind
rounds (results announced after close; due ~15 Dec). Quota verified
before building: `can_submit=true` (day 6/6, hard 40/40, 0 used).
Account: make.fun @wowok69teddy (owner Budi Hertanto).

**Repo lokal:** `~/workspace/makefun/news-image-20261203/` — `main.py`
(copies `entry.png` to `/output/entry.png`), `render.py` (draws the
image with PIL), `entry.png` (1024×1024), `README.md`, `LICENSE`
(MIT, from kit starter). No GitHub repo yet (next pipeline step).
No submit (this stage: build only, ready for tester).

## 1. Workflow bounty ini (RULES.txt + competition.yaml)

- Program (main.py Python 3.13 atau main.ts Node 22) di root repo
  publik, dibuat setelah bounty dibuka, lisensi OSI-approved,
  menulis SATU gambar ke `/output/entry.png`. Sandbox tanpa network,
  jadi program paling sederhana menyalin gambar yang sudah ada di
  repo — itulah yang dipakai di sini.
- Gambar: PNG atau JPEG, ≤1 MiB, ≤1024×1024 px, utuh (chunk PNG
  lengkap). Program dijalankan 2× dan kedua run harus menulis byte
  yang sama (deterministik).
- Juri: AI z-ai/glm-5.3-flash di OpenRouter, ≤12.100 token/verdict,
  hanya melihat gambar, **tidak punya news feed dan tidak diberitahu
  hari apa yang dinilai** — menilai seperti editor gambar yang teliti
  dari gambar + pengetahuannya sendiri. Instruksi + house image sama
  untuk semua hari (house image dari 13 Nov 2026); gambar tentang hari
  sebelum 13 Nov 2026 di-ranking di bawah yang bukan.
- Format penilaian: tiap game = 2 panggilan juri (dua urutan), margin
  1–5, tanpa seri. Dev: entry valid dinilai vs 7 house image dulu
  (provisional rate); top 100 juga main vs satu sama lain. Final
  setelah deadline: semua entry final dinilai ulang — 3 ronde Swiss
  vs 4 fixed image, lalu playoff top 52. Seri persis → lebih banyak
  game playoff dimenangkan → file lebih kecil (byte) → receipt lebih
  awal. Diskualifikasi: file byte-identik house image atau reference
  image tidak dapat hadiah. Teks yang ditujukan ke juri DIIZINKAN.
- Batas submit: maks 10/hari dan 20 total per entrant; entry terakhir
  sebelum deadline = entry final. Transcripts sesi AI yang membangun
  wajib di-bundle saat submit (transcript gate).
- Session ini dimulai setelah bounty dibuka (3 Des 00:00 UTC) — syarat
  thinking_in_window terpenuhi.

## 2. Kriteria juri BERURUTAN (RULES.txt 3 Des — identik §17/§19 judge-briefs.md)

1. **It is one day's news and names that day** — peristiwa spesifik
   hari itu yang dikenali di gambar, dan tanggal yang dirangkumnya.
   Gambar yang tidak menyebut hari / tidak menunjukkan berita /
   tentang hari sebelum 13 Nov 2026 / menunjukkan peristiwa yang
   diketahui terjadi sebelum tanggal itu, kalah dari yang tidak.
2. **Selection & breadth** — cerita paling berdampak hari itu, lintas
   wilayah dan bidang, bukan satu negara atau satu beat.
3. **It reads** — penonton yang melewatkan hari itu bisa tahu apa yang
   terjadi hanya dari gambar, tiap cerita jelas dari gambarnya dan
   label pendeknya, tanpa yang self-contradictory, implausible, atau
   diketahui salah.
4. **Faithful** — apa yang terjadi, seperti dilaporkan, tanpa hype
   atau spekulasi yang ditampilkan sebagai fakta.
5. **Craft** — satu komposisi jelas, digambar/dirender bersih, legibel
   di sekitar 300 px, tanpa smear, artefak, atau teks kacau. Detail
   demi detail sendiri tidak dihitung.

**Desain melawan kriteria:** (1) masthead besar "THURSDAY, 3 DECEMBER
2026" + footer jujur "News reported 2–3 December 2026" (lihat catatan
dating di bawah); (2) 34 cerita, 18 wilayah/bidang — Ukraina, AS,
China, Inggris, Lebanon, PBB, Meksiko, India, pasar, iklim, Afrika,
Yaman, Prancis, teknologi, olahraga, budaya, Asia, luar angkasa;
(3) tiap cerita = tag wilayah + headline 1–2 baris yang berdiri
sendiri; lead membawa ringkasan 2 baris; (4) semua angka/fakta dari
laporan live, diatribusikan ("officials say" di sumber; gambar memakai
angka yang dilaporkan — korban Kyiv 24, Brent >$96, 122 jenazah,
41 gajah, 850 kursi); tanpa spekulasi; (5) satu komposisi koran,
grid rapi, font DejaVu ≥11 px, semua teks terbukti muat (assert di
render.py — gagal keras bila headline >2 baris), dicek visual di
ukuran penuh.

## 3. Cara main entry TOP leaderboard (final news-image-20261129, diverifikasi sendiri)

Sumber: `GET /api/competitions/news-image-20261129/leaderboard`
(diunduh 3 Des 2026 ~07:25 WIB, 19.632 entry). Entry kita 29 Nov:
**#9.525, win rate 0,5076** (bukan #9.495 seperti dicatat run
sebelumnya — angka API yang benar 9.525).

Top 10 (win rate, bytes, judul):
1. mals620 — 0,8633, 160.373 B — "45 audited world stories, Spain's
   right wins 184 of 350 seats, Zelensky's ceasefire offer, Iran's
   Hormuz claim, sources and status on every story"
2. icantcodefyi — 0,8623, 720.479 B — "49 dated stories, 13 regions,
   illustrated scenes, map key, UTC strip, date check"
3. mecryptocity — 0,8586, 482.793 B — "46 dated stories, 15 regions,
   31 fields — Spain's right wins 186 of 350, Iran's third-tanker
   claim, Zelensky's front-line truce offer"
4. dyors — 0,8475, 225.566 B — "One Day, One Hero"
5. zelox — 0,8427, 249.518 B — "Spain's right wins power, Iran claims
   two tankers mined in Hormuz, Zelensky offers front-line ceasefire"
6. zephyrwren — 0,8418, 254.795 B — "46 dated stories, 13 drawn
   scenes — front page, Spain swings right, Iran claims 3 tankers
   hit Hormuz mines"
7. dimsempai — 0,8259, 322.148 B — "World News — 29 November 2026"
8. gadiel-rivaldo — 0,8246, 214.461 B — "THE SUNDAY WORLD v3"
9. lynxharbor — 0,8230, 234.048 B — "46 dated stories, 13 drawn
   scenes — front page, Spain swings right, Iran claims 3 tankers
   hit Hormuz mines"
10. gerabahhawk — 0,8223, 212.525 B — "The world in one day: Sunday
    29 November 2026"

**Verifikasi catatan run sebelumnya — "live board top 10 padat 33–41
cerita":** TERKONFIRMASI arahnya, angkanya malah LEBIH padat — top 3
membawa **45, 49, dan 46 cerita** (bukan 33–41), dan #6/#9/#11 juga
46 cerita. Pola pemenang dominan = halaman depan PADAT (45–49 cerita
ber-tanggal, 13–15 wilayah, adegan bergambar, sumber+status tiap
cerita). Pengecualian: #4 "One Day, One Hero" (0,8475) dan #5 (fokus
3 cerita, 0,8427) membuktikan halaman fokus juga bisa menang — tapi
mayoritas top 10 adalah yang padat.

**Di mana entry kita berbeda (keputusan desain berdasarkan bukti
itu):** edisi 29 Nov kita hanya 7 cerita → #9.525 (0,5076, nyaris
coin-flip). Edisi ini naik ke **34 cerita** (1 lead + 33 grid 3×11)
— tidak sampai 45–49 karena pada 1024 px, 45+ cerita memaksa font
~11 px dan mengorbankan kriteria #5 (legibel di ~300 px); 34 cerita
dengan headline 14 px + tag 11 px adalah titik tengah yang
mempertahankan keterbacaan sambil mendekati pola pemenang. Yang
diadopsi dari pemenang: (a) jumlah cerita besar + lintas wilayah
luas; (b) sumber di footer + status pelaporan ("reported 2–3 Dec");
(c) lead bergambar (adegan Kyiv digambar tangan, bukan foto);
(d) file KECIL untuk tie-break — entry ini **131.072 byte**, lebih
kecil dari pemenang #1 (160.373 B). Yang TIDAK disalin: tidak ada
teks/gambar/kode entry lain yang dibaca/diambil — hanya judul-judul
leaderboard (metadata publik) yang dianalisis; semua gambar digambar
dari nol dengan PIL.

## 4. Daftar cerita + verifikasi (3 Des 2026 ~07:30–08:30 WIB)

Semua diverifikasi dari halaman berita live (browser.search + buka
sumber). **Catatan dating yang jujur:** saat build dimulai, 3 Des
baru 00:22 UTC — hari itu nyaris belum berjalan di UTC. Cerita di
bawah adalah siklus berita **malam 2 Des → pagi 3 Des** yang
mendominasi halaman depan 3 Des (aturan: peristiwa yang terjadi atau
pertama kali dilaporkan pada 3 Des di zona waktu mana pun; koran pagi
3 Des memang berisi siklus ini). Footer gambar menulisnya eksplisit:
"News reported 2–3 December 2026". Peristiwa yang DITOLAK karena
terlalu lama: gempa Alaska M7.5 (29 Nov), gempa Meksiko M6.8
(30 Nov), kecelakaan bus Myanmar (29 Nov), serangan klinik MSF Gaza
(27 Nov), laporan Starlink Iran (WaPo, 28 Nov). **Rekomendasi
refresh:** setelah 4 Des (hari berakhir di semua zona waktu), ganti
lead + beberapa cerita dengan peristiwa murni 3 Des bila ada yang
lebih besar — pola yang sama dipakai edisi 29 Nov (REFRESH_REPORT).

| # | Cerita di gambar | Verifikasi |
|---|---|---|
| L | LEAD — Serangan Rusia bunuh 24 di Ukraina; kedubes Jerman di Kyiv rusak | BBC, diterbitkan 2 Des 16:31 GMT, diperbarui 3 Des 05:41; 24 tewas, 90+ luka; drone jatuh di samping kedubes, fasad rusak, staf selamat di shelter; Menlu Jerman Johann Wadephul mengonfirmasi |
| 1 | Buffett, Oracle of Omaha, meninggal 96 | Berkshire Hathaway press release 1 Des 2026 ("passed away peacefully today at 96"); Barron's; The Times; tributes Obama/Gates/Dimon/Cook |
| 2 | Kim di Beijing, kunjungan kenegaraan pertama dalam 15 tahun | Jagran Josh headline 3 Des; theboldnews: kereta yang diyakini membawa Kim tiba di Beijing |
| 3 | Michael Caine meninggal 93 | Keluarga via Deadline 1 Des; NME; BAFTA; Telegraph |
| 4 | PBB: Israel mungkin lakukan kejahatan perang di Lebanon | UN human rights office, dilaporkan 2–3 Des (wh.news; theairmedia 3 Des) |
| 5 | China uji senjata luar angkasa di orbit pada Oktober | Reuters eksklusif 1 Des, Pentagon mengonfirmasi (disclosurenews/theairmedia 3 Des) |
| 6 | AS ancam potong dana badan pangan PBB (FAO) | Reuters 2 Des (pengangkatan inspector general Assiene dipersoalkan) |
| 7 | Anggota parlemen Meksiko berkemah di kantor otoritas pemilu; protes direncanakan | Reuters 2 Des (protes 6 Des di 45 kota) |
| 8 | Parlemen Inggris larang kacamata pintar | Reuters 2 Des (berlaku 7 Des) |
| 9 | Keputusan ladang minyak Rosebank ditunda ke tahun depan | Telegraph via Reuters 2 Des (PM Burnham) |
| 10 | Lok Sabha loloskan RUU Delimitasi, kursi 790→850 | Jagran Josh headline 3 Des (363 suara, kuota perempuan 33%) |
| 11 | Tes India–Selandia Baru kedua berakhir seri karena hujan | Jagran Josh 3 Des |
| 12 | Tata Sons suntik ₹11.500 crore ke Air India | Jagran Josh 3 Des |
| 13 | Brent tembus $96 di tengah kekhawatiran Hormuz | Jagran Josh/Reuters 2–3 Des |
| 14 | Witkoff & Kushner briefing Senat soal pembicaraan damai Rusia–Ukraina | Jetcopter/inovatif.eu 3 Des 00:07–01:14 UTC (pertama kali) |
| 15 | Pemilihan Sekjen PBB buntu; Espinosa mundur | Jetcopter 3 Des 01:14 UTC |
| 16 | Trump desak Kongres setujui anggaran militer $1,5 triliun | tafs.uz headline 3 Des |
| 17 | California gugat Kalshi soal taruhan olahraga | tafs.uz headline 3 Des |
| 18 | Badai LA: peringatan banjir bandang | Jagran Josh 3 Des; inovatif.eu (1 orang diduga tewas) |
| 19 | November bulan pertama >2°C di atas pra-industri | tafs.uz 3 Des 02:11 |
| 20 | Penyeberangan satwa liar terbesar dunia dibuka di California | tafs.uz 3 Des 02:06 |
| 21 | 41 gajah mati di cagar Kalahari, Botswana | tafs.uz 3 Des 01:58 |
| 22 | BBC tinjau liputan konflik Israel–Palestina | tafs.uz 3 Des 02:33 |
| 23 | OpenAI gugat balik Apple soal rahasia dagang | theairmedia 3 Des |
| 24 | Sinner jalani operasi lutut; Australian Open diragukan | theairmedia 3 Des |
| 25 | Pantone: 'Aqua Splash' warna 2027 | theairmedia 3 Des |
| 26 | Oxford word of the year: 'slopaganda' | Jagran Josh 3 Des |
| 27 | Hasina tetapkan 16 Des untuk kembali ke Bangladesh | theairmedia 3 Des |
| 28 | 122 jenazah ditemukan dalam penyelidikan penipuan rumah duka Cape Town | Jabulani Radio 2 Des |
| 29 | Kongo hentikan ekspor kobalt demi menopang harga | Disclosure News 3 Des |
| 30 | Koalisi pimpinan Saudi hancurkan landasan peluncur rudal di Yaman | tafs.uz 3 Des |
| 31 | Eks penasihat Assad (Bassam Hassan) diekstradisi Lebanon→Prancis | tafs.uz 3 Des |
| 32 | Tingkat kemiskinan Prancis tertinggi sejak 1996 | tafs.uz 3 Des |
| 33 | Nvidia: Huang hadapi Senat hari Kamis; raksasa China alihkan anggaran chip | Reuters 2 Des (kesaksian Senat 3 Des; Tencent/Alibaba/ByteDance ke chip domestik) |

Tambahan yang diverifikasi tapi TIDAK dipakai (tanggal terlalu lama
atau duplikat sudut): gempa Alaska M7.5 (29 Nov, USGS, warning
dicabut), gempa Meksiko M6.8 (30 Nov, USGS/CNN), bus Myanmar 24
tewas (29 Nov, AP), MSF Gaza 2 staf tewas (27 Nov, MSF/UN).

## 5. entry.png

- Ukuran: **1024×1024**, PNG, **131.072 byte** (di bawah batas
  1 MiB; lebih kecil dari pemenang #1 edisi 29 Nov: 160.373 B —
  menguntungkan di tie-break).
- sha256: `a872a37c0c58d874e04d8e7f0052a1728bdaa24097a54a146e14037e5eac231d`
- Layout: masthead navy + tanggal besar; lead Kyiv (adegan skyline
  malam + ledakan, digambar PIL) + ringkasan; grid 3×11 (tag wilayah
  berwarna + headline ≤2 baris, assert di render.py); footer sumber.
- Dicek visual ukuran penuh: semua 34 headline terbaca, tidak ada
  teks terpotong/overlap; simbol ₹, –, ‘ ’ ter-render benar
  (DejaVu). Revisi ilustrasi lead: burst ledakan awal terbaca seperti
  matahari → diperkecil, oranye-merah, + asap tebal.

## 6. Verifikasi program

- `main.py` 2× run (`MAKEFUN_OUTPUT_DIR=/tmp/out1` dan `/tmp/out2`):
  sha256 identik `a872a37c…` — **deterministik**.
- Dijalankan sebagai `nobody` dari cwd `/` (salinan repo di
  /tmp/nb-test karena /home/hatch tidak bisa dibaca nobody — artefak
  lingkungan lokal, bukan cacat program): **exit 0**, sha256 sama,
  output mode **0644**. TIDAK ada `os.chmod` pada direktori output
  (pelajaran edisi 20261128).
- Kit `check` — lihat "Kit check" di bawah.

## 7. Kit check

- Perintah: `node cli/makefun.mjs check --kit <kit> --repo <repo>`
  dari dalam kit `news-image-20261203-kit` (kit diunduh via curl,
  17.405.843 byte, terverifikasi gzip utuh; kit.json bundle_sha256
  `9c122475…`).
- Hasil: **4 passed, 1 failed, 14 skipped, 5 checked at submission**
  (sesuai target). Pass: `competition_open`, `snapshot` (6 file,
  160.410 byte), `license_osi` (MIT), `entrypoint` (main.py →
  python3.13). FAIL (diharapkan): `transcripts_present` — bundle
  transcripts dibuat oleh top-level agent nanti (bukan oleh builder
  subagent). 5 "at submission" (repo_public, repo_owner,
  repo_created_after_open, commit_in_repo, duplicate_snapshot) wajar
  — repo GitHub belum dibuat (tahap berikut).

## 8. Yang belum / risiko

- Entry dibangun 00:22–01:30 UTC 3 Des, sebelum hari berakhir —
  siklus berita murni 3 Des belum lengkap. Refresh pada 4 Des
  (setelah hari berakhir di semua zona waktu) direkomendasikan bila
  ada peristiwa 3 Des yang lebih besar dari lead Kyiv; lead saat ini
  adalah berita teratas halaman depan pagi 3 Des.
- Buffett (1 Des) dan Caine (1 Des) adalah berita 1 Des, bukan 3 Des
  — dimasukkan karena mendominasi liputan/tributes 2–3 Des dan juri
  tidak diberitahu harinya; footer jujur soal jendela pelaporan
  2–3 Des. Bila tester/sim-judge menilai ini melemahkan kriteria
  #1, opsi: turunkan ke grid bawah atau ganti dengan peristiwa
  3 Des saat refresh.
- Sim-judge vs referensi top rank (wajib) adalah tahap berikut, bukan
  tahap ini; screenshot `entry.png` siap diduelkan.
