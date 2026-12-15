# RESEARCH r1 — One Formula, Same Face (u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
Rank kita #belum-ada, paid top 4, pot $2, field 2330 subs live 15 Des 08:1x WIB, gratis.

## Skill yang benar-benar dibaca
makefun-all-free, makefun-error-lessons, makefun-execution-gates, makefun-leaderboard-patterns.
Spek resmi: GET /requirements + detail kompetisi (rules + judge brief verbatim).

## Spek persis (live)
- program main.py/main.ts menulis /output/entry.txt, UTF-8 1-1000 karakter. Tie-break: byte lebih kecil.
- Juri glm-5.3-flash pairwise, urutan kriteria: (1) formula reusable lock face+style+light,
  template+3 scene+checklist; (2) FACE LOCK: fitur konkret checkable (face shape, eye spacing,
  brow, nose, mouth, skin, hairline), 3 scene tidak drift ke lookalike; (3) STYLE+LIGHT LOCK:
  medium, palette, texture, key+rim, contrast, colour temperature, repeatable persis;
  (4) REUSABILITY: slot bernama + default pose/wardrobe/camera/scene, ganti tanpa rusak lock,
  berlaku karakter lain; (5) CHECKLIST konkret pass/fail: eye, hands, drift, light direction,
  palette creep, texture noise. "Length for its own sake does not count."
- Blind 3 ronde, belum ada ronde dinilai = TIDAK ada board top berbayar bounty ini untuk
  dipelajari. Bukti sekeluarga (dari brief sweep): Lock the Character r1 #3669 r2 #3079
  skor ~440-467rb (formula generik kalah); Product Photo r2 #1198 skor 540004.

## Analyze — kondisi menang dari bukti
Kriteria juri berurutan = alokasi karakter ikut urutan: face lock paling padat+terukur,
lalu style/light terpin angka, slot+default ringkas, checklist pass/fail numerik.
1000 char adalah budget keras: tiap baris harus melayani >=2 kriteria sekaligus.
Formula generik (nama+rambut+senyum, "cinematic lighting, consistent style") terbukti
kalah di sekeluarga — kata sifat tanpa angka tidak bisa dicek/diulang orang kedua.

## Sudut sudah dipakai / kalah
- Generik Milo-style: nama + 3 sifat wajah + "same style/lighting" (Lock Character #3xxx).
- Daftar prompt lepas per scene tanpa blok lock yang sama persis.
- Checklist kabur ("check face looks same") tanpa ambang pass/fail.
- Scene yang ikut mengubah cahaya (sunset/beach noon) = light lock bocor oleh scene.

## Celah belum dipakai (strategi r1)
1. Jangkar wajah ASIMETRIS + TERUKUR: rasio wajah, jarak mata = 1 lebar mata, tanda unik
   satu sisi (tahi lalat/bekas luka alis) — lookalike generik gagal di tanda satu sisi.
2. Blok LOCK verbatim yang ditempel utuh di tiap scene (ditulis sekali, dirujuk "LOCK+"
   di scene agar hemat char tapi eksplisit tidak boleh diubah/diringkas).
3. Light anti-scene: cahaya resep TIDAK mewarisi ambient scene; scene cuma set dressing.
   Key/rim sudut+jam+Kelvin+rasio kontras dipin angka, catchlight jam 10 = bukti visual.
4. Palette hex tertutup (5 warna) = palette creep bisa dicek objektif.
5. Negative lock singkat (never: ...) melawan drift paling umum.
6. Swap-test reusability: ganti nama+6 jangkar = karakter baru, sisa formula utuh.
7. Checklist ambang numerik pass/fail per item (rasio, posisi catchlight, hitung warna).

## Hipotesis
Entry ini menyerang komponen skor face lock + style/light lock, buktinya brief juri
menaruh keduanya di urutan 2-3 dan formula generik sekeluarga finis #3079-3669.
Falsifikasi: r1 di luar ~#500 / skor <550rb = kepadatan angka tidak dibaca juri sebagai
lock; r2 pivot ke narasi karakter lebih hidup, kurangi angka.
Prediksi r1: top ~15% field (blind, noise besar; bukan janji paid top 4 dari 2330).

## 15 kandidat (sketsa sudut, diadu muse-ember sbg saringan kasar)
C01 asimetri+rasio wajah, hex palette, key/rim sudut+K, LOCK verbatim, checklist numerik
C02 grid pengukuran wajah ala paspor (mm), studio light diagram, slot tabel
C03 seed-phrase mantra diulang tiap scene, gaya cat air, checklist visual
C04 negative-prompt dominan (never-list panjang), wajah sederhana
C05 karakter ikonik kostum tetap (jaket merah) sbg jangkar, scene kota
C06 film-still 35mm grain, palette teal-oranye, wajah sinematik
C07 claymation stop-motion, tekstur sidik jari, light lampu meja
C08 komik tinta 4 warna flat, outline tebal, halftone
C09 foto editorial majalah, beauty dish, kulit pori nyata
C10 anime cel-shade, mata besar khas, rim neon
C11 lukisan minyak klasik chiaroscuro, wajah Rembrandt triangle
C12 pixel-art sprite sheet, palette 8 warna, light datar
C13 blueprint teknis: callout bernomor di wajah, spesifikasi insinyur
C14 dua lapis: DNA wajah 6 gen + resep cahaya 4 angka, swap-test
C15 checklist-first: formula dibangun mundur dari 8 tes pass/fail
Hasil adu + pairwise top-5 dicatat di bawah setelah judge jalan.
Blind: perbandingan vs bukti sekeluarga = bukti, bukan veto (aturan 76).
Audit 5 gate: gate0 kuota can_submit=true left5 (sweep 08:16); gate2B 15 kandidat+
muse-ember+pairwise; gate3 audit keamanan+d deterministik 2x; bekukan rank n/a (belum ada entry).

## Hasil adu
muse-ember-1.1:free ranking: C01>C14>C02>C15>C13>C03>C04>C07>C12>C09>C05>C10>C11>C08>C06
(saringan kasar, rho 0,389 belum tervalidasi — bukan bukti).
Pairwise top-5 manual vs kriteria juri berurutan: C01>C14 (asimetri satu sisi+LOCK verbatim
mengalahkan DNA-6 yang masih generik), C01>C02 (grid mm rapuh saat crop/pose berubah,
rasio relatif tahan), C01>C15 (checklist-first melemahkan face lock urutan-2),
C01>C13 (blueprint mengorbankan style/light yang repeatable). Pemenang: C01,
diperkuat swap-test C14 + ambang checklist C15.
