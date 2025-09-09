# Konfigurasi untuk format PEB 2022 versi 3

BBOX_CONFIG = [
    ("HeaderParser2022v3", (30, 30, 330, 135)),
    ("BeaDanCukai12022v3", (330, 50, 585, 87)),
    ("BeaDanCukai22022v3", (330, 87, 585, 135)),
    ("EksportirParser2022v3", (30, 135, 330, 218)),
    ("Pemilik2022v3", (30, 217, 330, 300)),
    ("Penerima2022v3", (30, 357, 330, 415)),
    ("PPJK2022v3", (30, 299, 330, 357)), 
    ("Pembeli2022v3", (30, 415, 330, 592)), # Pembeli, Data Pengangkutan, Data Peti Kemas
    ("DokumenPelengkapPabean2022v3", (330, 135, 585, 592)), # Pabean, Pusat Logistik, Penyerahan, Transaksi, Kemasan
    ("DataPengangkutan2022v3", (30, 472, 585, 534)),   
    ("DataTransaksiEkspor2022v3", (330, 135, 585, 592)),
    ("DataBarangEkspor2022v3", (30, 591, 585, 615)),
    ("DBE492022v3", (49, 615, 245, 710)),
    ("DBE502022v3", (245, 615, 345, 710)),
    ("DBE512022v3", (345, 615, 420, 710)),
    ("DBE522022v3", (420, 615, 510, 710)),
    ("DBE532022v3", (510, 615, 585, 710)),
    ("DataPenerimaanNegara2022v3", (35, 652, 575, 704)), # Penerimaan Negara, Pemberitahuan Pabean Impor
]