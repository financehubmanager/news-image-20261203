# SIM-JUDGE REPORT — news-image-20261129

- Model proxy: deepseek/deepseek-v4.1-flash:free (deepseek; BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank)
- NEW: /tmp/sim-news3/new
- OLD: /tmp/sim-news3/old
- REF: REF-NI29-top1 — known result: news-image-20261129 FINAL #1 (mals620), judge score 0.8633, 45 stories
- Panggilan deepseek: 4 (max 8/run) | token total: 22330
- Panel win rate NEW: 0.50 (1.0/2 duel)

## Verdict: WORTH SUBMIT (weak)

new beats old, but loses most reference duels: the revision is a real improvement yet still below published top entries; submit if the cutoff is near, otherwise iterate on the reference-duel reasons

## Duel

### NEW vs OLD

- call order NEW-first: winner NEW margin +2, deciding criterion #1; reason: A wins because its health story fits the 3 Dec 2026 news day, while B includes an Ebola trial event from 30 Nov/1 Dec, violating the one-day requirement.
  - k1: A — A's measles item is dated/published 2 Dec; B's Ebola trial is a 30 Nov/1 Dec event, not a 2-3 Dec story.
  - k2: tie — Both use the same 44-story layout and broad cross-region/beat selection; the health swap does not materially change breadth.
  - k3: A — B's Ebola item is known not to belong to the day, while A's health item is consistent with the date.
  - k4: A — A reports a current 2 Dec health story; B presents an older trial as part of the day's news.
  - k5: tie — Layout, legibility, and rendering are essentially identical.
- call order OLD-first: winner NEW margin +2, deciding criterion #1; reason: B wins because it keeps the same broad front page while replacing A's out-of-date Ebola story with a correctly dated 2 Dec measles story and listing Ebola in the date-check exclusions.
  - k1: B — Both name Thursday 3 December 2026, but A includes an Ebola item from 1 Dec while B excludes it.
  - k2: B — Both are broad 44-story grids, but B's health replacement is more current for the day.
  - k3: B — B avoids a known out-of-date health story, making the page read more coherently.
  - k4: B — B's measles item is dated 2 Dec and sourced; A's Ebola item is not a 2-3 Dec event.
  - k5: tie — Layout, legibility, and rendering are essentially equal.
- **hasil duel: NEW (avg margin +2.0)**

### NEW vs REF-NI29-top1

- call order NEW-first: winner REF-NI29-top1 margin +3, deciding criterion #1; reason: B wins on criterion 1: it is explicitly one day (29 Nov 2026), while A mixes 2 and 3 Dec stories. B also reads more clearly and broadly.
  - k1: B — B is explicitly all Sunday 29 Nov 2026, while A mixes 2 and 3 Dec stories despite claiming 3 Dec.
  - k2: B — B's map and region/field counts make cross-region breadth clearer; A is broad but less systematic.
  - k3: B — B's lead, illustrations, and labels make the day easier to follow; A's dense small text is harder to parse.
  - k4: tie — Both use status badges and sourced labels without obvious contradictions.
  - k5: B — B has cleaner hierarchy and more legible composition; A is text-heavy and cramped.
- call order REF-NI29-top1-first: winner REF-NI29-top1 margin +2, deciding criterion #1; reason: A wins on the first criterion because it is a consistent one-day 29 Nov edition, while B mixes 2 and 3 Dec despite claiming every story is from 3 Dec; A also has slightly broader explicit coverage.
  - k1: A — A is explicitly a single-day 29 Nov edition; B names 3 Dec but includes 2 Dec stories.
  - k2: A — A shows 45 stories plus a world map and region/field counts, giving slightly broader explicit coverage.
  - k3: A — A's dates and date-check are consistent; B's footer conflicts with its 2 Dec story dates.
  - k4: tie — Both use sources and status labels without obvious hype or unsupported speculation.
  - k5: B — B's cleaner grid and larger text are more legible than A's very dense page.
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