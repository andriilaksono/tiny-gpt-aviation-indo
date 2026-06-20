# Tiny GPT: Regulasi & Keselamatan Penerbangan ✈️

Proyek ini adalah implementasi *Large Language Model* (LLM) berskala kecil (Tiny GPT) yang dibangun dari awal menggunakan arsitektur Transformer dan PyTorch. Model ini dilatih secara khusus menggunakan *corpus* berbahasa Indonesia dengan domain spesifik: **Regulasi dan Kepatuhan Keselamatan Udara**.

Repositori ini dikembangkan sebagai bagian dari tugas Proyek Data Mining ST167.

---

## Fitur Utama

* **Arsitektur Transformer:** Menggunakan blok Multi-Head Attention kustom.
* **Domain Specific Corpus:** Menggunakan dataset ~2000 kata hasil *scraping* dari Wikipedia terkait regulasi keselamatan penerbangan sipil dan insiden aviasi.
* **Komparasi Tokenizer:** Mengimplementasikan dan membandingkan dua mode *subword tokenization* menggunakan pustaka `sentencepiece`:
  * **BPE (Byte-Pair Encoding)**
  * **Unigram**

---

## Prasyarat

Pastikan Anda memiliki Python terinstal. Pustaka utama yang dibutuhkan:

* `torch`
* `sentencepiece`
* `wikipedia-api` (untuk *scraping* corpus)

Instalasi dependensi:

```bash
pip install torch sentencepiece wikipedia-api numpy
```

---

## Cara Penggunaan

### 1. Membuat Corpus

Jalankan skrip ini untuk mengunduh teks secara otomatis dan menyusunnya menjadi file `corpus.txt`.

```bash
python buat_corpus.py
```

### 2. Melatih Tokenizer

Skrip ini akan menghasilkan model tokenizer BPE dan Unigram berdasarkan dataset yang telah dibuat.

```bash
python latih_tokenizer.py
```

### 3. Melatih dan Menjalankan Model

Jalankan perintah berikut untuk memulai proses training Transformer dan menghasilkan teks (Anda dapat mengubah `MODE_TOKENIZER` di dalam skrip antara `"bpe"` atau `"unigram"`):

```bash
python tinygpt.py
```

---

## Hasil Analisis (Ringkasan)

Berdasarkan eksperimen dengan dataset berskala mini, pendekatan tokenisasi Unigram terbukti sedikit lebih stabil dan menghasilkan struktur kata bahasa Indonesia yang lebih utuh dibandingkan BPE, yang cenderung memotong suku kata secara kurang presisi pada dataset kecil.

---

## Author

**Andri Laksono** — S1 Informatika, Universitas Amikom Yogyakarta.