# SIM-JUDGE REPORT — u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5

- Model proxy: deepseek/deepseek-v4.1-flash:free (deepseek; BUKAN juri asli z-ai/glm-5.3-flash — sinyal RELATIF, bukan prediksi rank)
- NEW: /tmp/sim-new
- OLD: /tmp/sim-old
- REF: REF-Donut-Pro — known result: Referensi eksternal kuat (bukan entry orang lain): resep donat brioche gaya profesional — cold ferment 8-12 jam, autolyse 30 mnt, hidrasi 65%, semua gram, 2 topping, 3 tips spesifik. Ditulis sebagai benchmark, bukan disalin.
- Panggilan deepseek: 4 (max 8/run) | token total: 14365
- Panel win rate NEW: 1.00 (2.0/2 duel)

## Verdict: WORTH SUBMIT

new beats old and wins a majority of the panel; submit, then keep the reasons below for the next round

## Duel

### NEW vs OLD

- call order NEW-first: winner NEW margin +2, deciding criterion #1; reason: A is more complete and beginner-proof because it includes the bicarb and salt in the method and gives clearer mixing and doneness cues; B's omission of those dry ingredients from the steps is the key difference.
  - k1: A — A includes bicarb and salt in the mixing step; B lists them but omits them from the method.
  - k2: A — A gives more beginner cues: soft butter, eggs one at a time, round tin, and top springs back.
  - k3: A — A's 'moist crumb,' 'warm banana scent,' and 'golden crumb' are more appetizing and specific.
  - k4: A — Both have two distinct variations, but A's 'instant espresso' is more precise than B's ambiguous 'espresso'.
  - k5: B — B's 'no streaks' and 'sinks the middle' are slightly more specific signs, though both cover all required tips.
- call order OLD-first: winner NEW margin +2, deciding criterion #2; reason: B wins the first differing criterion, beginner clarity, because its method and doneness cues are more explicit; A's later edge in description and tips is not large enough to override.
  - k1: tie — Both give the same one-pound formula in lb and grams with mixing, baking, and temperature.
  - k2: B — B is clearer for beginners with round tin, soft butter, eggs one at a time, full dry ingredients, and top-springs-back doneness.
  - k3: A — A's 'smell from the hall' and 'damp crumb' are more specific, though B's 'moist' is more appetizing.
  - k4: tie — Both offer the same two distinct variations: chocolate-espresso and pecan crumble.
  - k5: A — A's tips give sharper signs ('no streaks,' 'sinks the middle') and a more specific banana-flavor note.
- **hasil duel: NEW (avg margin +2.0)**

### NEW vs REF-Donut-Pro

- call order NEW-first: winner NEW margin +5, deciding criterion #1; reason: Criterion 1 is decisive: Entry A is the required complete five-pound banana cake, while Entry B is a brioche doughnut recipe and therefore fails the primary requirement.
  - k1: A — A is a complete five-pound banana cake with one pound each of flour, butter, sugar, eggs, and bananas in pounds and grams, plus mixing, baking, and temperature; B is not banana cake.
  - k2: A — A gives clear sequential beginner-friendly steps, pan size, oven temperature, doneness signs, and timing.
  - k3: A — A specifically evokes moist banana crumb, warm aroma, and toffee-like banana flavor; B describes doughnuts well but not banana cake.
  - k4: A — A offers two distinct banana-cake variations, while B offers doughnut toppings and is not a five-pound banana cake.
  - k5: A — A's tips directly address overmixing for moist crumb, oven opening for even rise, and ripe bananas for banana flavor with reasons.
- call order REF-Donut-Pro-first: winner NEW margin +5, deciding criterion #1; reason: Criterion 1 decisively favors B because it is the complete one-pound banana cake with all required ingredients in pounds and grams plus mixing, baking, and temperature; A is a doughnut recipe and fails the core category.
  - k1: B — B is the exact one-pound banana cake with lb and gram measures, mixing, baking, and temperature; A is doughnuts.
  - k2: B — B gives a simpler beginner sequence with oven temp, tin, doneness, and timing; A is more advanced.
  - k3: B — B specifically evokes banana aroma and toffee-like warm crumb; A describes doughnuts, not banana cake.
  - k4: B — B's choc-espresso and pecan crumble are distinct banana-cake variations; A's are doughnut toppings.
  - k5: B — B's tips cover overmixing/moistness, oven-opening/rise, and ripe-banana flavour with reasons; A's tips are frying-focused.
- **hasil duel: NEW (avg margin +5.0)**

## Framing yang direplikasi (RULES.txt kit, dossier-view/v1)

- Contact sheet: cover di atas muat 768x480, sisanya sebaris di bawah di sel kecil (140px), tidak pernah diperbesar; satu JPEG per entry.
- Outline: outline.txt bila ada, else teks dossier.json dipotong ~3.500 karakter, else daftar file + deklarasi pertama.
- Duel: tanpa seri, margin 1-5, 2 panggilan (dua urutan), skor = rata-rata; kriteria pertama yang berbeda memutuskan kecuali kriteria berikut berbeda jauh lebih besar.

## Batasan jujur

- Model proxy (deepseek) seleranya BERBEDA dari juri asli (GLM-5.3-flash). Sim mengukur 'apakah revisi mengalahkan versi lama / referensi DI MATA MODEL INI', bukan rank asli.
- 4 anchor house tidak diketahui (screenshot/dossier mereka tidak tersedia), jadi tidak ada kalibrasi win rate absolut.
- Dinamika playoff/Swiss (Thankful: 3 game Swiss tidak cukup masuk playoff) tidak bisa disimulasikan dari duel.
- 1-2 duel per pasangan = sampel kecil; ulangi panel bila hasilnya split/imbang sebelum mengambil keputusan submit.