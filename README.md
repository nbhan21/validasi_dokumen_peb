# Validasi Dokumen PEB

**Otomatisasi validasi dokumen Pemberitahuan Ekspor Barang (PEB) terhadap Invoice menggunakan Python.**

Alat ini mengekstrak data dari dokumen PEB (format PDF) dan Invoice (format gambar), mencocokkan pasangan dokumen, lalu memvalidasi kesesuaian data seperti harga FOB, nomor invoice, dan mata uang. Hasil validasi diekspor ke laporan Excel.

## Fitur

- **Ekstraksi PEB** — Mendukung 5 format PEB: `2016_v1`, `2016_v2`, `2022_v1`, `2022_v2`, `2022_v3`
- **Identifikasi Format Otomatis** — Mendeteksi format PEB berdasarkan tata letak halaman PDF
- **Ekstraksi Invoice** — Menggunakan AI (LayoutLM `impira/layoutlm-document-qa`) untuk membaca nomor invoice, total harga, dan mata uang dari gambar
- **Pencocokan Dokumen** — Mencocokkan file PEB dengan Invoice berdasarkan nama file (prefix `PEB-` / `Invoice-`)
- **Validasi Data** — Membandingkan harga FOB, nomor invoice, dan mata uang antara PEB dan Invoice
- **Laporan Excel** — Output berupa file Excel dengan sheet: Hasil Validasi, Data Invoice, dan Data PEB per format
- **Multipage Invoice** — Mendukung invoice multi-halaman

## Struktur Proyek

```
├── main.py                       # Entry point utama
├── validator.py                  # Logika pencocokan & validasi dokumen
├── format_identifier.py          # Identifikasi format PEB dari PDF
├── invoice.py                    # Ekstraksi invoice dengan LayoutLM
├── old_main.py                   # Versi lama main (cadangan)
├── requirements.txt              # Dependensi Python
├── extractors/
│   ├── peb_extractor.py          # Ekstraktor data PEB dari PDF
│   └── invoice_extractor.py      # Ekstraktor data invoice dari gambar
├── formats/
│   ├── format_2016_v1.py         # BBOX config PEB 2016 v1
│   ├── format_2016_v2.py         # BBOX config PEB 2016 v2
│   ├── format_2022_v1.py         # BBOX config PEB 2022 v1
│   ├── format_2022_v2.py         # BBOX config PEB 2022 v2
│   └── format_2022_v3.py         # BBOX config PEB 2022 v3
├── input/
│   ├── pebs/                     # Letakkan file PDF PEB di sini
│   └── invoices/                 # Letakkan file gambar invoice di sini
└── output/                       # Hasil laporan Excel
```

## Instalasi

1. Clone repositori:
   ```bash
   git clone https://github.com/nbhan21/validasi_dokumen_peb.git
   cd validasi_dokumen_peb
   ```

2. Install dependensi:
   ```bash
   pip install -r requirements.txt
   ```

3. Pastikan **Tesseract OCR** terinstal di sistem dan terdaftar di PATH.

## Penggunaan

1. Masukkan file PDF PEB ke folder `input/pebs/`
2. Masukkan file gambar invoice (PNG/JPG/JPEG) ke folder `input/invoices/`
3. Jalankan program:
   ```bash
   python main.py
   ```
4. Hasil validasi akan tersimpan di `output/Laporan_Validasi_Dokumen_Final.xlsx`

## Cara Kerja

1. **Ekstraksi Invoice** — Semua file gambar invoice diproses menggunakan LayoutLM untuk mendapatkan nomor invoice, total harga, dan mata uang.
2. **Ekstraksi PEB** — Setiap file PDF PEB dibaca halaman per halaman; format terdeteksi secara otomatis, lalu data diekstrak berdasarkan konfigurasi bounding box sesuai format.
3. **Pencocokan** — Nama file PEB (tanpa prefix `PEB-`) dicocokkan dengan nama file invoice (tanpa prefix `Invoice-`).
4. **Validasi** — Harga FOB, nomor invoice, dan mata uang dibandingkan. Perbedaan harga dengan toleransi > 1 akan ditandai sebagai "Tidak Sesuai".
5. **Laporan** — Semua hasil ditulis ke file Excel multipage.

## Dependensi

- `pdfplumber` — Ekstraksi teks dari PDF
- `pandas` & `openpyxl` — Pembuatan laporan Excel
- `pytesseract` & `pillow` — OCR untuk gambar invoice
- `transformers` — Model LayoutLM untuk Document QA
- `torch` — Backend untuk model transformer

## Lisensi

MIT License — lihat file [LICENSE](LICENSE).

## Author

**Naufal Bhanu** — [@nbhan21](https://github.com/nbhan21)
