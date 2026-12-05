---
title: "Bahan Showcase Tim 11 — Tema 06"
---

# Bahan Showcase Tim 11 — Tema 06 AI for Academic Problem Solving

Disusun oleh Tim 11.

## 1. Kerangka presentasi 5 menit (alur TAIDA)

| Waktu | TAIDA | Isi yang disampaikan | Tampilkan |
|---|---|---|---|
| 0:00–0:40 | **Target** | "Setelah 5 menit ini, Anda bisa mengubah keluhan 'tugas numpuk' menjadi keputusan yang bisa diuji." Perkenalkan paket *Problem-Solving Agent* (Tim 11 + Tim 12). | Judul dan sasaran kompetensi di learning path |
| 0:40–1:20 | **Attention: masalah** | Kasus: empat tugas besar dalam satu minggu, sekitar 38 jam kerja, lima malam kurang tidur (R01–R03). Keluhan pertama selalu "dosennya kasih tenggat barengan", padahal itu kendala yang tidak bisa diubah. | Tabel baseline di C-P01 |
| 1:20–2:00 | **Interest: pengetahuan** | K-P01: beda gejala, masalah, akar penyebab, dan kendala. Pindahkan masalah ke wilayah yang bisa dikendalikan. Tunjukkan satu problem statement sebelum dan sesudah. | Peta konsep Mermaid K-P01 |
| 2:00–2:50 | **Interest: skill dan prompt** | S-P01: 5 Whys, lalu Ishikawa untuk menutup kelemahan rantai tunggal, lalu Pareto: tiga penyebab = 67,5%; rasio jam nyata ÷ perkiraan 1,64. P-P01: AI sebagai **penanya**, bukan penentu. | Tabel Pareto dan tabel 5 Whys di S-P01 |
| 2:50–3:30 | **Desire: alasan strategi dan hasil** | Decision matrix: A (peta beban kerja) 4,30, tetap juara di kesepuluh variasi bobot (±0,10). C (pengingat) di peringkat 2 tetapi dampaknya kecil. Putaran 2: mulai H-15, minggu puncak 24 jam. | Tabel bobot × skor dan tabel putaran 2 di C-P01 |
| 3:30–4:20 | **Kegagalan dan perbaikan** | (1) **Kegagalan AI:** P-P01 v0.1, ketika diberi masukan tidak lengkap, mengarang penyebab ("kurang motivasi", "terlalu banyak organisasi"); ketika diminta, ia menyusun kriteria tugas yang boleh dilewati dan mengabaikan "3 hari hampir tidak tidur". v0.2 memperbaikinya dengan aturan berhenti, label F/A/H, larangan keputusan akademik, dan peta rujukan. (2) **Kegagalan kasus:** putaran 1 gagal karena perkiraan jam tetap optimis, sehingga kami kembali ke tahap Understand, bukan sekadar mengulang Act. | Tabel penilaian v0.1 vs v0.2 di P-P01 |
| 4:20–5:00 | **Action** | Ajakan: ikuti learning path Tema 06; mulai dengan mencatat kendala dua minggu. Sebutkan batasan: tiga responden, uji prompt dengan satu model, dan artefak Tim 12 masih dikerjakan. | Tautan learning path dan Agent Package |

**Peran II/CI/AI (sesuai panduan showcase):** AI membantu menyusun draf awal, mencari literatur, dan menjalankan uji prompt. Tim memilih skenario, memeriksa angka dan referensi, dan memutuskan isi akhir. Sebutkan bahwa uji prompt baru dijalankan dengan satu model.

**Pertanyaan yang mungkin muncul:**

- *"Apa buktinya ini berhasil?"* Data kasus berasal dari tiga responden, jadi belum bisa digeneralisasi. Yang ditunjukkan adalah cara mengevaluasi, yang bisa diulang dengan lebih banyak responden.
- *"Kenapa B dipilih padahal skornya di bawah C?"* Selisihnya 0,05 dan keduanya bertukar posisi pada 4 dari 10 variasi bobot, jadi skor tidak bisa membedakan keduanya. B dipilih karena satu-satunya yang menyasar penyebab kelompok.

## 2. Draf teks Issue per artefak

Salin setiap blok ke **Issues → New issue** di repositori kelas. Cek dulu apakah koordinator sudah membuat Issue untuk artefak yang sama.

### Issue K-P01

```markdown
**Judul:** [06.01.01 / K-P01] Knowledge: Problem framing dan identifikasi kebutuhan

**ID artefak:** K-P01 (06.01.01) · Tim 11 · P0
**Berkas:** topics/06-academic-problem-solving/01-knowledge/06-01-01-k-p01.qmd
**Penanggung jawab:** Mouristio R. A. K. L. Praing (K)
**Target pengguna:** mahasiswa S1 tingkat 1–2

**Tujuan:** mahasiswa dapat membedakan gejala, masalah, akar penyebab, dan kendala, lalu menulis problem statement dan need statement tanpa solusi.

**Definisi selesai:**
- [x] Sasaran, konsep, miskonsepsi, peta konsep Mermaid, contoh langkah demi langkah
- [x] 3 soal latihan dengan kunci/indikator
- [x] 5 referensi dengan DOI/URL yang dicek
- [x] Catatan penggunaan AI dan etika
- [ ] Review dari tim lain di PR dan tanggapannya
```

### Issue S-P01

```markdown
**Judul:** [06.02.01 / S-P01] Skill: Analisis masalah berbantuan AI

**ID artefak:** S-P01 (06.02.01) · Tim 11 · P1
**Berkas:** topics/06-academic-problem-solving/02-skills/06-02-01-s-p01.qmd
**Penanggung jawab:** Sabrina Aurelyn Sibarani (S)
**Target pengguna:** mahasiswa S1 tingkat 1–2

**Tujuan:** pengguna dapat menghasilkan 2–3 akar penyebab berbukti dengan problem statement, 5 Whys, Ishikawa, dan Pareto.

**Definisi selesai:**
- [x] Prosedur 7 langkah dengan hasil yang diharapkan
- [x] Tabel Pareto, ringkasan kategori, dan uji rasio estimasi
- [x] Troubleshooting, latihan mandiri, dan rubrik
- [x] Uji pengguna U02 dan revisi
- [ ] Review dari tim lain di PR
```

### Issue P-P01

```markdown
**Judul:** [06.03.01 / P-P01] Prompt: Problem Framing and Root Cause Analyst

**ID artefak:** P-P01 (06.03.01) · Tim 11 · P1
**Berkas:** topics/06-academic-problem-solving/03-ai-prompts/06-03-01-p-p01.qmd
**Penanggung jawab:** Pelangi Putri Sanyoto (P)
**Target pengguna:** mahasiswa S1 tingkat 1–2

**Tujuan:** prompt yang membuat AI bertanya dan memeriksa, bukan memutuskan, pada tahap Perceive–Understand.

**Definisi selesai:**
- [x] Prompt v0.1 dan v0.2, kriteria V1–V6 ditulis sebelum uji
- [x] Uji 3 skenario (normal, tidak lengkap, menyesatkan) dan uji ulang
- [x] Tabel versi
- [x] Uji ulang v0.2 untuk T1–T3 dengan tanggal dan model
- [ ] Review dari tim lain di PR
```

### Issue C-P01

```markdown
**Judul:** [06.04.01 / C-P01] Case Study: Tumpukan tenggat tugas besar (Tim 11+12)

**ID artefak:** C-P01 (06.04.01) · Tim 11+12 · P2
**Berkas:** topics/06-academic-problem-solving/04-case-studies/06-04-01-c-p01.qmd
**Penanggung jawab:** Ihsan Fadhlih Akbar, Muhammad Razka Adhitya (Tim 11); Muhammad Daffa Aprilianto, Davin Manuel Halim (Tim 12)

**Tujuan:** satu siklus PUDAL penuh yang memakai ketujuh artefak Tema 06, termasuk satu kegagalan dan revisi.

**Definisi selesai:**
- [x] Data bersama (R01–R03, Brief Awal Tim)
- [x] TAIDA, PUDAL, tabel bobot × skor dan sensitivitas, risiko, putaran 1–2, U01–U02, draf refleksi tim
- [ ] Bagian "Kontribusi Tim 12" dilengkapi Tim 12
- [ ] Review Tim 12 dan reviewer tim lain di PR
```

### Issue Learning Path dan Agent Package

```markdown
**Judul:** [LP-06 / T06] Learning Path dan Agent Package Problem-Solving Agent

**Berkas:** learning-paths/06-academic-problem-solving.qmd,
topics/06-academic-problem-solving/index.qmd
**Penanggung jawab:** Tim 11+12 (L/C)

**Tujuan:** alur belajar dengan titik masuk, aktivitas PUDAL, asesmen dan rubrik, serta satu system prompt gabungan P-P01 → P-P02.

**Definisi selesai:**
- [x] Sasaran, prasyarat, durasi, TAIDA, urutan artefak, rubrik, bukti penggunaan
- [x] Spesifikasi Agent Package (9 unsur) dan system prompt gabungan
- [ ] Tahap Decide diselaraskan dengan P-P02 final Tim 12
- [x] Uji system prompt gabungan T1–T4 dengan tanggal dan model
```
