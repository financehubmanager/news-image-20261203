# SIM-JUDGE REPORT — news-image-20261129

- Model proxy: deepseek/deepseek-v4.1-flash:free (deepseek; BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank)
- NEW: /tmp/sim-news4/new
- OLD: /tmp/sim-news4/old
- REF: REF-NI29-top1 — known result: news-image-20261129 FINAL #1 (mals620), judge score 0.8633, 45 stories
- Panggilan deepseek: 4 (max 8/run) | token total: 19060
- Panel win rate NEW: 0.50 (1.0/2 duel)

## Verdict: WORTH SUBMIT (weak)

new beats old, but loses most reference duels: the revision is a real improvement yet still below published top entries; submit if the cutoff is near, otherwise iterate on the reference-duel reasons

## Duel

### NEW vs OLD

- call order NEW-first: winner NEW margin +3, deciding criterion #1; reason: A wins on the first criterion because it is more clearly a 3 Dec 2026 edition: it replaces more stale 2 Dec items with verified same-day events, and its map/region counts strengthen breadth.
  - k1: A — Both name 3 Dec 2026, but A visibly carries more verified 3 Dec stories while B retains more 2 Dec-rooted items.
  - k2: A — A adds a world map with region/field/continent counts and broader verified 3 Dec coverage; B lacks the map.
  - k3: tie — Both are readable newspaper layouts with clear labels; A's map and B's date-check box are similarly legible.
  - k4: A — A's extra stories are framed as verified 3 Dec reports with status badges and date-check exclusions.
  - k5: A — Both are clean, but A's from-scratch map adds a clear compositional element without hurting legibility.
- call order OLD-first: winner NEW margin +3, deciding criterion #1; reason: B wins on the first criterion because it shows more of the named day's specific news, and its added map/breadth and more plausible story set reinforce the advantage.
  - k1: B — Both name 3 Dec 2026, but B visibly carries more verified 3 Dec stories while A retains more 2 Dec carryover.
  - k2: B — B adds a world map with 11 regions/8 fields/4 continents and broader verified events; A has no region/field counts.
  - k3: B — B's replaced stories are clearer and more plausible, while A includes questionable items such as the Eurovision/Khamenei line.
  - k4: B — B foregrounds reported/verified events and avoids more of A's speculative or implausible claims.
  - k5: tie — Both are clean, legible newspaper compositions; B's extra map does not hurt readability.
- **hasil duel: NEW (avg margin +3.0)**

### NEW vs REF-NI29-top1

- call order NEW-first: winner REF-NI29-top1 margin +3, deciding criterion #1; reason: Criterion 1 decides: B is a coherent single-day 29 Nov 2026 edition, while A's own outline says many stories including the lead are still from 2 Dec, undermining its 3 Dec claim.
  - k1: B — B is explicitly a single-day 29 Nov 2026 edition, while A admits 14/44 stories including the Kyiv lead are still rooted on 2 Dec despite claiming 3 Dec.
  - k2: tie — Both are broad multi-region sheets with similar story counts and region/field coverage.
  - k3: B — B's card layout and short labels are easier to parse as a day summary; A's dense grid and stale lead create inconsistency.
  - k4: B — B's date discipline and status labels are more faithful; A's 'every one from 3 Dec' claim conflicts with its 2 Dec-rooted stories.
  - k5: B — B has clearer card separation and illustrations; A is clean but very dense at contact-sheet size.
- call order REF-NI29-top1-first: winner REF-NI29-top1 margin +3, deciding criterion #1; reason: A wins criterion 1 because it is a true single-day 29 Nov 2026 edition, whereas B mixes in 2 Dec stories despite its 3 Dec masthead; B's cleaner layout does not outweigh that core date failure.
  - k1: A — A explicitly covers Sunday 29 Nov 2026, while B's outline admits 14 of 44 stories are still rooted on 2 Dec.
  - k2: tie — Both offer broad multi-region, multi-field coverage with maps and counts (A 45 stories; B 44 stories, 11 regions, 8 fields).
  - k3: B — B's larger lead and cleaner grid make the day's events easier to scan and understand.
  - k4: A — A gives every story a status label, while B only badges the lead and big stories.
  - k5: B — B has a cleaner, less cramped composition and more legible hierarchy.
- **hasil duel: REF-NI29-top1 (avg margin -3.0)**

## Framing yang direplikasi (RULES.txt kit, dossier-view/v1)

- Contact sheet: cover di atas muat 768x480, sisanya sebaris di bawah di sel kecil (140px), tidak pernah diperbesar; satu JPEG per entry.
- Outline: outline.txt bila ada, else teks dossier.json dipotong ~3.500 karakter, else daftar file + deklarasi pertama.
- Duel: tanpa seri, margin 1-5, 2 panggilan (dua urutan), skor = rata-rata; kriteria pertama yang berbeda memutuskan kecuali kriteria berikut berbeda jauh lebih besar.

## Batasan jujur

- Model proxy (deepseek) seleranya BERBEDA dari juri asli (GLM-5.3-flash). Sim mengukur 'apakah revisi mengalahkan versi lama / referensi DI MATA MODEL INI', bukan rank asli.
- 4 anchor house tidak diketahui (screenshot/dossier mereka tidak tersedia), jadi tidak ada kalibrasi win rate absolut.
- Dinamika playoff/Swiss (Thankful: 3 game Swiss tidak cukup masuk playoff) tidak bisa disimulasikan dari duel.
- 1-2 duel per pasangan = sampel kecil; ulangi panel bila hasilnya split/imbang sebelum mengambil keputusan submit.