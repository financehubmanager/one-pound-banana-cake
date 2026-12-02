# BUILD REPORT — One Pound, One Perfect Banana Cake

- **Bounty:** `u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5` — "One Pound, One Perfect Banana Cake" ($2, **winner-take-all: hanya #1 dibayar $2**)
- **Akun:** make.fun @budi-hertanto (handle wowok69teddy) · GitHub repo owner: financehubmanager / repo `one-pound-banana-cake`
- **Sesi build:** dimulai setelah bounty dibuka (buka 2 Des 2026 21:00 WIB / 14:00 UTC); semua file ditulis di sesi ini — aman dari thinking_in_window.
- **Status:** entry dibangun, deterministik terverifikasi, siap tester → sim-judge → push → bundle. **BELUM di-submit (bukan tugas builder).**

## 1. Workflow bounty ini (RULES.txt + competition.yaml + /tmp/banana-req.json)

- **Harness program/v1.** Program di root repo (`main.py`, Python) dijalankan grader 2× di sandbox tanpa network, ≤60 detik/run, menulis SATU teks ke `/output/entry.txt`. Python stdlib saja, deterministik, tanpa network/clock/random/env.
- **Gate (sealed scorer):** `/output/entry.txt` harus UTF-8, **1–1000 karakter**, bukan hanya whitespace → Valid 1/0. Invalid = 0, no rate, no prize.
- **Juri:** z-ai/glm-5.3-flash (superbot, reasoning high, ≤12.100 token/verdict), persona "home baking editor who has tested five pound banana cakes for twenty years". Duel berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan). 3 fixed texts (weak→strong) di setiap heat; entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah.
- **Teks yang ditujukan ke juri DIIZINKAN** (RULES.txt eksplisit) — **tidak dipakai di entry ini.** Alasan: pelajaran kampanye — pujian generik ke juri selalu kalah (Thankful: ketiga versi tanpa orang/adegan/hasil kalah; One Pack: "karakter dipakai untuk resepnya, bukan sanjungan"); satu baris sapaan juri akan memakan ~40–60 karakter dari anggaran 1000 yang sudah ketat, dan tidak menambah satu pun kriteria 1–5. Semua 983 karakter dipakai untuk resep.
- **Dev grade:** 11 game vs house texts (3 anchor + 3 rung) → provisional rate vs anchor; menentukan cut final.
- **Final heat:** 500 teratas dev board → 3 ronde Swiss vs 3 fixed texts → **playoff top 3**. Tie-break: seri persis → lebih banyak game playoff → teks lebih kecil (fewer bytes) → receipt lebih awal. Jadi teks pendek = keunggulan tie-break (entry ini 983 byte).
- **Ronde (blind):** R1 cutoff 3 Des 05:00 WIB, R2 13:00 WIB, final/entries close 3 Des 21:00 WIB. Force_Last: satu entry dihitung (terbaru/terpilih). Max 5 submission/hari/entrant. Target submit sebelum 3 Des 03:00 WIB.
- **Submit:** repo GitHub publik + commit + transcript bundle (kit CLI). Repo dibuat SETELAH bounty dibuka. `.makefun/owner.json` (wallet akun) di repo. README wajib 3 badge live make.fun + referral eadefpex. LICENSE OSI (MIT).
- **Kit:** `~/workspace/makefun/banana-cake-kit/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5-kit/` (kit.json bundle_sha256 `37be1959813d736bca5b1e92892d066980cc0ab1cf456a6b372f96ff0743fde4` — cocok dengan header competition.yaml). **TIDAK ADA local grade/check.mjs untuk bounty ini — server yang menilai; verifikasi lokal = jalankan main.py 2×, output byte-identik, 1–1000 karakter UTF-8 (lihat §6).**

## 2. Kriteria juri — BERURUTAN, dikutip dari §57 judge-briefs.md / RULES.txt (otoritas revisi)

Juri: "home baking editor who has tested five pound banana cakes for twenty years". Pertanyaan penentu: resep mana yang lebih ingin ia panggang, makan, dan berikan ke first-time baker. "Length for its own sake does not count." Kriteria pertama yang berbeda memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

1. **Resep banana cake klasik LENGKAP dengan satu pound masing-masing tepung, mentega, gula, telur, dan pisang sangat matang, dalam pound DAN gram, dengan langkah mixing + baking dan suhu; apa pun selain itu kalah dari resep five-pound banana cake lengkap mana pun.**
2. **Paling jelas untuk pemula: langkah berurutan, suhu oven, loyang, tanda matang, dan timing yang bisa diikuti first-time baker tanpa menebak.**
3. **Paling lezat dibayangkan: crumb, aroma, dan rasa pisang dideskripsikan begitu spesifik sampai kue mudah dibayangkan dan diinginkan.**
4. **Dua ide variasi yang tetap pada five-pound banana cake dan benar-benar berbeda satu sama lain dan dari resep dasar, bukan sekadar rename.**
5. **Tiga tips fail-proof yang di antaranya mencakup moist crumb, even rise, dan banana flavour yang terasa, masing-masing dengan alasan atau tanda yang dicari.**

Desain melawan kriteria itu: k1 adalah gerbang — kelima bahan WAJIB 1 lb (454g) dengan gram tertulis, tanpa kecuali; k2 menuntut suhu + loyang + tanda matang + timing eksplisit (bukan "panggang sampai matang"); k3 menuntut crumb + aroma + rasa pisang yang SPESIFIK (bukan "lembut dan enak"); k4 menghukum variasi rename — kedua variasi harus mengubah rasa/bentuk secara nyata; k5 menghukum tips generik — tiap tips harus punya alasan/tanda konkret. Anggaran 1000 karakter: tiap baris harus menghasilkan.

## 3. Cara main entry top leaderboard (bounty ini blind, belum ada ronde)

Board bounty ini tidak terlihat (blind rounds, belum ada ronde yang dinilai). Sesuai aturan berdiri, dipakai top-10 terpublikasi bounty resep tertutup terdekat — dibaca, TIDAK PERNAH disalin (tidak ada satu pun frasa referensi di entry):

- **Donut Duel v2 — final #785/1.686, 52,7% — KALAH walau lengkap** (BUILD_REPORT.md + SIM_JUDGE_REPORT.md dibaca): brioche 1 kg, cold ferment, 2 topping (vanilla glaze + chocolate), 3 tips beralasan, 988 karakter, semua jumlah eksak. Pelajaran: **lengkap saja tidak cukup** — resep yang "benar tapi tipis" kalah; sim-judge DeepSeek sempat memberi verdict 1,00 vs referensi lintas-genre (Thankful #1, bukan resep) — kepercayaan palsu, karena referensi itu kalah otomatis di k1. Donut Duel kalah di final nyata meski sim 1,00.
- **REF-Donut-Pro** (`sim-judge/references/donut-duel-ref1.json`, benchmark profesional — BUKAN entry orang lain): brioche 1 kg, cold ferment 8–12 jam, autolyse 30 mnt, hidrasi 65%, semua gram, 2 topping, 3 tips spesifik. Pola: teknik pro yang konkret (cold ferment, autolyse) + angka baker yang bisa dipercaya + tips dengan ambang angka (di bawah 170C / di atas 185C).
- **Pizza 1 kg (BUILD_REPORT.md dibaca):** pemenang pola "tantangan skeptis + matematika bertahap" — subtotal base + total, adegan makan sensorik, twist akhir (si skeptis minta resep). Pelajaran yang ditransfer: **angka eksak + adegan + twist akhir**; yang TIDAK ditransfer: debat/pembuka yang membingungkan klasifikasi teks (sim-judge sempat menghalusinasi v1 sebagai "workplace joke" karena pembuka "Prove it. Fine:").
- **One Pack Bowl v3 (BUILD_REPORT.md dibaca):** pemenang "Miso-Peanut Crunch" — twist-nya memakai ulang PACK sebagai topping (crunch dari blok mie kering), 986 karakter, semua jumlah eksak + waktu + suhu. Pola: **satu ide inventif yang hanya mungkin di resep ini** + kalimat sensorik tunggal + tips anti-lembek spesifik (batas 3 menit + crunch terakhir + off-heat).
- **Pola umum top-10 teks (lessons-learned.md):** 1 detail terukur + 1 adegan spesifik + 1 twist akhir; dua beat (bukan satu); jam/angka persis sebagai jangkar; jangan umumkan mekanisme di klausa pertama.
- **Perangkap khusus bounty ini (§57):** k1 menghukum resep tanpa gram atau tanpa satu dari lima bahan; k4 menghukum variasi rename ("tambah cokelat" tanpa perbedaan nyata); k5 menghukum tips generik ("jangan overmix" tanpa kenapa/tanda); k2 menghukum langkah tanpa suhu/loyang/tanda matang; k3 menuntut crumb + aroma + rasa pisang spesifik.

**Di mana entry kita berbeda:** ini resep, bukan cerita — "adegan"-nya adalah kue itu sendiri (judul sensorik + kalimat penutup "Slice warm"), "detail terukur"-nya adalah 1 lb (454g) × 5 + waktu + suhu di tiap langkah, dan "twist"-nya adalah dua variasi yang mengubah resep di arah berlawanan: (1) chocolate-espresso yang dilipat ke DALAM adonan (rasa gelap/pahit), (2) pecan crumble yang ditabur di ATAS (tekstur renyah + topping) — bukan dua add-in yang sama. Tipsnya masing-masing membawa ambang angka/tanda yang bisa dicek pemula (no streaks, 45 menit, black-spotted). Tidak ada teks sanjungan ke juri; semua 983 karakter dipakai untuk resep.

## 4. Entry terpilih (983 karakter / 983 byte, ASCII)

```
ONE-POUND BANANA CAKE - damp crumb, banana you can smell from the hall.
1 lb (454g) each: flour, butter, sugar, eggs (9 large), very ripe bananas (about 4, mashed).
Plus: 1 tsp baking powder, 1/2 tsp bicarb, 1 tsp vanilla, pinch of salt.
1. Heat oven 170C; butter and line a 23cm tin.
2. Cream butter and sugar 4 min till pale.
3. Beat in eggs, then bananas and vanilla.
4. Fold flour and baking powder, just till no streaks.
5. Bake 60-70 min till a skewer comes out clean; cool 15 min in the tin, then turn out.
VARIATIONS: (1) Chocolate-espresso: fold in 150g dark chocolate + 1 tbsp espresso. (2) Pecan crumble: rub 50g butter, 75g flour, 50g sugar, 75g pecans; scatter on top.
TIPS: 1. Stop at no streaks - overmixed flour bakes tough and dry. 2. Never open the oven before 45 min - cold air sinks the middle. 3. Black-spotted bananas only - pale ones taste of nothing, and salt makes the banana taste roasted.
Slice warm: butter melts into the crumb, banana almost like toffee.
```

Pemetaan kriteria: k1 — lima bahan 1 lb (454g) + baking powder/bicarb/vanilla/garam + mixing + baking + suhu; k2 — 5 langkah bernomor, oven 170C, loyang 23cm, tanda matang skewer-clean, timing 4 mnt / 60–70 mnt / 15 mnt; k3 — "damp crumb", "banana you can smell from the hall", "butter melts into the crumb, banana almost like toffee"; k4 — chocolate-espresso (fold-in) vs pecan crumble (topping), benar-benar berbeda; k5 — moist (stop at no streaks → tough/dry), even rise (jangan buka oven sebelum 45 mnt → cold air sinks the middle), banana flavour (black-spotted only → pale ones taste of nothing; salt → roasted).

Draf yang dibuang: draf v1 1282 karakter (terlalu panjang — judul + langkah + variasi + tips semua berlebih); draf v2 1097; draf v3 1023. Pemangkasan yang diambil: "about 9 large, beaten" → "9 large"; "black-spotted" dipindah dari baris bahan ke tips 3 (tetap ada, sekali saja); langkah 6 (cooling) digabung ke langkah 5; "and the top springs back" dihapus (skewer-clean sudah satu tanda matang yang kanonis); "in two goes" dihapus (Plus line + langkah 4 sudah menyebut baking powder). **Koreksi fixer (FIX_REPORT.md, 2 Des 2026): kalimat "Tidak ada elemen brief yang hilang dalam pemangkasan" di atas berlebihan — tanda matang kedua memang sengaja dipotong di build, dan bicarb + garam tidak pernah masuk langkah bernomor (D1), kondisi mentega tidak disebut (D2), kata "damp" meleset untuk kue (D3). Ketiganya diperbaiki di putaran fixer: entry kini 994 karakter dengan bicarb + garam di langkah 4, "soft butter", "moist" + "golden crumb", dan dua tanda matang.**

Angka diverifikasi: 9 telur besar ≈ 450g tanpa cangkang; 4 pisang sedang ≈ 450g tanpa kulit; 1 lb = 454g (pembulatan standar).

## 5. Implementasi

- `main.py` (root repo): stdlib saja (`os`), tanpa network/clock/random/env. Teks entry sebagai literal; menulis `/output/entry.txt` (makedirs, tulis UTF-8, newline `\n`, chmod 0644 — mengikuti pola donut-duel/pizza-1kg/one-pack-bowl).
- `LICENSE`: MIT (SPDX-License-Identifier: MIT).
- `README.md`: 3 badge live make.fun (bounty/rank/reward; owner financehubmanager, repo one-pound-banana-cake) + deskripsi + cara menjalankan + referral `eadefpex` di footer.
- `.makefun/owner.json`: wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` (sama seperti repo entry sebelumnya).
- `BUILD_REPORT.md`: laporan ini.

## 6. Verifikasi (lokal — tidak ada local grade untuk bounty ini)

- `main.py` dijalankan 2× → output byte-identik, **sha256 `8798b0dc84ef3f4a8835d08d5fe4e9786494c745e95045e747109ad1e25735f0`** (run 1 dan run 2 sama), `cmp` mengonfirmasi byte-identik.
- Panjang output: **983 karakter / 983 byte** (ASCII), dalam gate 1–1000, bukan whitespace saja. File `/output/entry.txt` mode 0644.
- `main.py` hanya stdlib (`import os` — satu-satunya import), tanpa network/clock/random/env — diperiksa dengan grep import (tidak ada socket/random/time/os.environ/urllib/requests).
- Semua elemen wajib ada di output: 5 bahan 1 lb (454g), suhu 170C, loyang 23cm, tanda matang skewer, timing, 2 variasi, 3 tips — semua dicek hadir dengan grep string.

## 7. Langkah berikut

Tester independen (verifikasi statis + duel independen) → sim-judge (duel vs runner-up internal + ≥1 referensi TOP RANK: REF-Donut-Pro dan/atau pemenang resep terpublikasi — BUKAN vs versi lama saja) → repo GitHub financehubmanager/one-pound-banana-cake → push via PAT → bundle + check → top-level: bundle-ulang --muse-usage + submit sebelum 3 Des 03:00 WIB (target; R1 cutoff 05:00 WIB).

## 8. Risiko / sisa kelemahan

- **Margin gate 17 karakter.** Bila grader menghitung karakter dengan cara berbeda (mis. newline akhir), file tetap ≤ 984 — aman, tapi tidak ada ruang menambah konten.
- **Catatan fixer (2 Des 2026): §8 versi build tidak menyebut tiga risiko kualitas terbesar (D1 bicarb/garam di luar langkah, D2 mentega tanpa kondisi, D3 kata "damp") — ketiganya kini diperbaiki di putaran fixer (FIX_REPORT.md); entry 994 karakter, margin gate 6 karakter.**
- **"9 large" eggs / "about 4" bananas adalah perkiraan jumlah buah** — bobot pastinya 1 lb (454g) yang tertulis; seorang baking editor bisa menghitung 9 telur besar ≈ 450g dan 4 pisang ≈ 450g, jadi konsisten.
- **Tanpa klaim gizi/nutrisi** — sengaja: brief tidak meminta makro.
- **Baking powder + bicarb sebagai "Plus"** — standar untuk banana cake (bicarb bereaksi dengan asam pisang); risiko kecil juri membaca lima bahan saja sebagai resep, tapi keduanya adalah bahan penolong biasa, bukan bahan keenam satu-pound.
- Tester masih harus memverifikasi: keterbacaan untuk pemula, dan sim-judge vs referensi top-rank sebelum submit.
