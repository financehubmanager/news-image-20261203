# SIM-JUDGE REPORT — news-image-20261129

- Model proxy: deepseek/deepseek-v4.1-flash:free (deepseek; BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank)
- NEW: /tmp/sim-news5/new
- OLD: /tmp/sim-news5/old
- REF: REF-NI29-top1 — known result: news-image-20261129 FINAL #1 (mals620), judge score 0.8633, 45 stories
- Panggilan deepseek: 4 (max 8/run) | token total: 22050
- Panel win rate NEW: 0.50 (1.0/2 duel)

## Verdict: WORTH SUBMIT (weak)

new beats old, but loses most reference duels: the revision is a real improvement yet still below published top entries; submit if the cutoff is near, otherwise iterate on the reference-duel reasons

## Duel

### NEW vs OLD

- call order NEW-first: winner NEW margin +4, deciding criterion #1; reason: Criterion 1 decides: A is a fully refreshed 3 December 2026 newspaper, while B still leads with a 2 December event and includes 14 stale stories. The visible masthead/lead mismatch in B makes A clearly stronger on the core one-day-news requirement.
  - k1: A — A is fully dated 3 Dec 2026, while B's lead and 14 stories are still 2 Dec events.
  - k2: A — Both are broad, but A selects the day's most impactful stories rather than stale prior-day items.
  - k3: A — A reads consistently as a 3 Dec paper; B's 2 Dec lead contradicts its 3 Dec masthead.
  - k4: A — A's lead is sourced to 3 Dec reporting, while B presents a previous-day attack under the 3 Dec date.
  - k5: tie — Both use the same clean newspaper layout and remain legible at contact-sheet size.
- call order OLD-first: winner NEW margin +4, deciding criterion #1; reason: Criterion 1 decides: B is a true 3 December 2026 one-day newspaper, while A's lead and many stories are still 2 December events despite the 3 December masthead.
  - k1: B — B's masthead and all stories are 3 Dec; A's lead and 14 stories are 2 Dec events under a 3 Dec masthead.
  - k2: B — Both have broad 44-story layouts, but B's selection is entirely current-day and includes more verified sources.
  - k3: B — B avoids the stale/contradictory lead; A presents prior-day events as part of 3 Dec.
  - k4: B — B's lead and subline are attributed to 3 Dec AP/Reuters; A's lead is a 2 Dec report.
  - k5: tie — Both use the same clean newspaper layout and remain legible at contact-sheet size.
- **hasil duel: NEW (avg margin +4.0)**

### NEW vs REF-NI29-top1

- call order NEW-first: winner REF-NI29-top1 margin +3, deciding criterion #3; reason: B wins because its clearer layout and readable story cards make the day's news comprehensible, while A's dense small text and meta date-check box hurt readability.
  - k1: tie — Both name a single day and date and present that day's stories.
  - k2: A — A shows slightly broader explicit regional/field counts and more column headlines, though B is also broad.
  - k3: B — B's larger cards, clear lead, and map make each story much easier to grasp at a glance; A's dense tiny columns are hard to read.
  - k4: tie — Both appear faithful to reported events with no obvious hype or contradiction visible.
  - k5: B — B has cleaner composition, stronger hierarchy, and better legibility; A is cramped and text-heavy.
- call order REF-NI29-top1-first: winner REF-NI29-top1 margin +2, deciding criterion #3; reason: B has a slightly stronger lead and breadth, but A is much more readable and better crafted, so the later readability/craft advantage decides it.
  - k1: tie — Both name the day/date and show same-day events.
  - k2: B — B's Ukraine lead is more globally impactful and its map card documents broad regional/field spread.
  - k3: A — A's image cards and short labels are easier to scan; B's dense columns and date-check meta box are harder to read.
  - k4: tie — Both present reported events without obvious hype or speculation.
  - k5: A — A has clearer visual hierarchy and more legible headlines/images at small size; B is text-heavy and tiny.
- **hasil duel: REF-NI29-top1 (avg margin -2.5)**

## Framing yang direplikasi (RULES.txt kit, dossier-view/v1)

- Contact sheet: cover di atas muat 768x480, sisanya sebaris di bawah di sel kecil (140px), tidak pernah diperbesar; satu JPEG per entry.
- Outline: outline.txt bila ada, else teks dossier.json dipotong ~3.500 karakter, else daftar file + deklarasi pertama.
- Duel: tanpa seri, margin 1-5, 2 panggilan (dua urutan), skor = rata-rata; kriteria pertama yang berbeda memutuskan kecuali kriteria berikut berbeda jauh lebih besar.

## Batasan jujur

- Model proxy (deepseek) seleranya BERBEDA dari juri asli (GLM-5.3-flash). Sim mengukur 'apakah revisi mengalahkan versi lama / referensi DI MATA MODEL INI', bukan rank asli.
- 4 anchor house tidak diketahui (screenshot/dossier mereka tidak tersedia), jadi tidak ada kalibrasi win rate absolut.
- Dinamika playoff/Swiss (Thankful: 3 game Swiss tidak cukup masuk playoff) tidak bisa disimulasikan dari duel.
- 1-2 duel per pasangan = sampel kecil; ulangi panel bila hasilnya split/imbang sebelum mengambil keputusan submit.
- **Catatan re-sim v5 (ditambahkan manual, bukan dari skrip):** kriteria diambil dari §19 judge-briefs.md (`news-image-20261129`) — RULES.txt identik antar hari edisi news-image; entry yang dinilai adalah `news-image-20261203` v5. Provider pertama Gemini gemini-3.5-flash GAGAL (HTTP 429, retry internal habis) sehingga panel ini dijalankan penuh dengan fallback DeepSeek deepseek-v4.1-flash:free (4 panggilan, 22.050 token). Kalibrasi TIDAK mentransfer antar provider — verdict ini opini DeepSeek, bukan pengganti verdict Gemini. **Inkonsistensi internal call-2 vs top-1:** field winner/margin call-2 = REF +2 (deciding k3), TAPI per-criterion call-2 justru menulis k3: NEW dan k5: NEW menang, dengan alasan yang menyebut NEW "much more readable" — bertentangan dengan winner-nya. Sinyal k3 vs top-1 karena itu noisy/split (call-1: REF menang k3 +3; call-2: per-criterion NEW menang k3/k5 namun winner tetap REF). Margin rata-rata −2,5 tetap dipakai sebagai hasil panel, tapi jangan dibaca sebagai kekalahan k3 yang bulat.
- **Perbandingan vs sim v4:** NEW vs OLD membaik +3,0 → +4,0 (k1, dua arah konsisten); NEW vs top-1 membaik −3,0 → −2,5 dan kriteria penentu BERGESER dari k1 (tanggal, v4) ke k3 (readability) — refresh penuh 14 cerita 2 Des berhasil menutup gap k1; sisa gap kini di k3/k5 (kepadatan grid 44 cerita + kotak DATE CHECK meta vs kartu besar top-1 yang lebih mudah dibaca di ukuran contact sheet).