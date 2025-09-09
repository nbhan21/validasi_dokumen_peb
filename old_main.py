import os
import pandas as pd
import pdfplumber
from collections import OrderedDict
import importlib

# Impor semua kelas parser dari file peb_extractor.py
from extractors.peb_extractor import *
# Impor fungsi identifikasi
from format_identifier import identify_format

def parse_page_with_config(page, bbox_config, parser_classes):
    """Fungsi untuk mem-parsing satu halaman berdasarkan konfigurasi BBox."""
    result = OrderedDict()
    for parser_name, bbox in bbox_config:
        ParserClass = parser_classes.get(parser_name)
        if ParserClass:
            parser_instance = ParserClass(page, bbox)
            parsed_data = parser_instance.parse()
            if parsed_data:
                result.update(parsed_data)
        else:
            print(f"Peringatan: Kelas parser '{parser_name}' tidak ditemukan.")
    return result

def main():
    folder_path = "D:/!Tugas Kuliah/!PKL/!project/Image Processing/pebpull/pebpull/all_dataset" # Ubah dengan path folder PEB "D:\!Tugas Kuliah\!PKL\!project\Image Processing\pebpull\pebpull\all_dataset"
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"Folder '{folder_path}' telah dibuat. Silakan letakkan file PDF Anda di sana.")
        return

    all_data_by_format = {}
    unrecognized = 0

    parser_classes = {
        # Format PEB 2016_v1
        'HeaderParser': HeaderParser, 
        'BeaDanCukai1': BeaDanCukai1,
        'BeaDanCukai2': BeaDanCukai2, 
        'EksportirParser': EksportirParser,
        'Penerima': Penerima,
        'PPJK': PPJK,        
        'DataPengangkutan': DataPengangkutan,        
        'DataPelabuhan': DataPelabuhan, 
        'DokumenPelengkapPabean': DokumenPelengkapPabean,
        'DataTempatPemeriksaan': DataTempatPemeriksaan, 
        'DataPerdagangan': DataPerdagangan,
        'DataTransaksiEkspor': DataTransaksiEkspor, 
        'DataPetiKemas': DataPetiKemas,
        'DataKemasan': DataKemasan,
        'DataBarangEkspor': DataBarangEkspor,
        'DBE44': DBE44, 'DBE45': DBE45, 'DBE46': DBE46, 
        'DBE47': DBE47, 'DBE48': DBE48, 'DBE49': DBE49, 
        'DataPenerimaanNegara': DataPenerimaanNegara,
        # Format PEB 2016_v2
        'HeaderParser2016v2': HeaderParser2016v2,
        'BeaDanCukai12016v2': BeaDanCukai12016v2,
        'BeaDanCukai22016v2': BeaDanCukai22016v2,
        'EksportirParser2016v2': EksportirParser2016v2,
        'PPJK2016v2': PPJK2016v2,
        'Penerima2016v2': Penerima2016v2,
        'Pembeli2016v2': Pembeli2016v2,
        'DataPengangkutan2016v2': DataPengangkutan2016v2,
        'DataPelabuhan2016v2': DataPelabuhan2016v2,
        'DokumenPelengkapPabean2016v2': DokumenPelengkapPabean2016v2,
        'DataTempatPemeriksaan2016v2': DataTempatPemeriksaan2016v2,
        'DataTransaksiEkspor2016v2': DataTransaksiEkspor2016v2,
        'DataPetiKemas2016v2': DataPetiKemas2016v2,
        'DataKemasan2016v2': DataKemasan2016v2,
        'DataBarangEkspor2016v2': DataBarangEkspor2016v2,
        'DBE422016v2': DBE422016v2, 'DBE432016v2': DBE432016v2,
        'DBE442016v2': DBE442016v2, 'DBE452016v2': DBE452016v2,
        'DBE462016v2': DBE462016v2, 'DBE482016v2': DBE482016v2,
        'DataPenerimaanNegara2016v2': DataPenerimaanNegara2016v2,
        # Format PEB 2022_v1
        'HeaderParser2022v1': HeaderParser2022v1,
        'BeaDanCukai12022v1': BeaDanCukai12022v1,
        'BeaDanCukai22022v1': BeaDanCukai22022v1,
        'EksportirParser2022v1': EksportirParser2022v1,
        'Pemilik2022v1': Pemilik2022v1,
        'Pembeli2022v1': Pembeli2022v1,
        'Penerima2022v1': Penerima2022v1,
        'PPJK2022v1': PPJK2022v1,
        'DataPengangkutan2022v1': DataPengangkutan2022v1,
        'DataTempatPemeriksaan2022v1': DataTempatPemeriksaan2022v1,
        'DataTransaksiEkspor2022v1': DataTransaksiEkspor2022v1,
        'DataBarangEkspor2022v1': DataBarangEkspor2022v1,
        'DBE452022v1': DBE452022v1, 'DBE462022v1': DBE462022v1,
        'DBE472022v1': DBE472022v1, 'DBE482022v1': DBE482022v1, 
        'DBE492022v1': DBE492022v1, 'DBE512022v1': DBE512022v1, 
        'DataPenerimaanNegara2022v1': DataPenerimaanNegara2022v1,
        # Format PEB 2022_v2
        'HeaderParser2022v2': HeaderParser2022v2,
        'BeaDanCukai12022v2': BeaDanCukai12022v2,
        'BeaDanCukai22022v2': BeaDanCukai22022v2,
        'EksportirParser2022v2': EksportirParser2022v2,
        'Pemilik2022v2': Pemilik2022v2,
        'Pembeli2022v2': Pembeli2022v2,
        'Penerima2022v2': Penerima2022v2,
        'PPJK2022v2': PPJK2022v2,
        'DataPengangkutan2022v2': DataPengangkutan2022v2,
        'DataTempatPemeriksaan2022v2': DataTempatPemeriksaan2022v2,
        'DataTransaksiEkspor2022v2': DataTransaksiEkspor2022v2,
        'DataBarangEkspor2022v2': DataBarangEkspor2022v2,
        'DBE452022v2': DBE452022v2, 'DBE462022v2': DBE462022v2,
        'DBE472022v2': DBE472022v2, 'DBE482022v2': DBE482022v2, 
        'DBE492022v2': DBE492022v2, 'DBE512022v2': DBE512022v2, 
        'DataPenerimaanNegara2022v2': DataPenerimaanNegara2022v2,
        # Format PEB 2022_v3
        'HeaderParser2022v3': HeaderParser2022v3,
        'BeaDanCukai12022v3': BeaDanCukai12022v3,
        'BeaDanCukai22022v3': BeaDanCukai22022v3,
        'EksportirParser2022v3': EksportirParser2022v3,
        'Pemilik2022v3': Pemilik2022v3,
        'Penerima2022v3': Penerima2022v3,
        'PPJK2022v3': PPJK2022v3,
        'Pembeli2022v3': Pembeli2022v3,
        'DokumenPelengkapPabean2022v3': DokumenPelengkapPabean2022v3,
        'DataPengangkutan2022v3': DataPengangkutan2022v3,
        'DataTransaksiEkspor2022v3': DataTransaksiEkspor2022v3,
        'DataBarangEkspor2022v3': DataBarangEkspor2022v3,
        'DBE492022v3': DBE492022v3, 'DBE512022v3': DBE512022v3,
        'DBE502022v3': DBE502022v3, 'DBE522022v3': DBE522022v3, 
        'DBE532022v3': DBE532022v3, 'DataPenerimaanNegara2022v3': DataPenerimaanNegara2022v3,                  
    }

    pdf_files = [f for f in os.listdir(folder_path) if f.lower().endswith(".pdf")]
    if not pdf_files:
        print(f"Tidak ada file PDF yang ditemukan di folder '{folder_path}'.")
        return

    for filename in pdf_files:
        print(f"\n--- Memproses file: {filename} ---")
        file_path = os.path.join(folder_path, filename)

        try:
            with pdfplumber.open(file_path) as pdf:
                first_page = pdf.pages[0]
                format_name = identify_format(first_page)

                if not format_name:
                    print(f"Format untuk file {filename} tidak dikenali. Melewati file ini.")
                    unrecognized += 1
                    continue

                format_module = importlib.import_module(f"formats.{format_name}")
                bbox_config = format_module.BBOX_CONFIG
                
                parsed_data = parse_page_with_config(first_page, bbox_config, parser_classes)
                parsed_data["__filename"] = filename
                parsed_data["__format_terdeteksi"] = format_name
                
                # PERUBAHAN 2: Menambahkan data ke dictionary sesuai formatnya
                if format_name not in all_data_by_format:
                    all_data_by_format[format_name] = []
                all_data_by_format[format_name].append(parsed_data)

        except Exception as e:
            print(f"Terjadi error saat memproses {filename}: {e}")

    # PERUBAHAN 3: Logika baru untuk menyimpan ke beberapa sheet
    if all_data_by_format:
        output_filename = "D:\!Tugas Kuliah\!PKL\!project\Image Processing\FIX_PEB\output\hasil_ekstraksi_peb.xlsx"
        
        # Menggunakan ExcelWriter untuk menulis ke beberapa sheet
        with pd.ExcelWriter(output_filename, engine='openpyxl') as writer:
            for format_name, data_list in all_data_by_format.items():
                print(f"Menyimpan {len(data_list)} baris data ke sheet: '{format_name}'")
                df_format = pd.DataFrame(data_list)
                df_format.to_excel(writer, sheet_name=format_name, index=False)

        print(f"Jumlah file yang formatnya tidak dikenali: {unrecognized}")
        print(f"\n--- Selesai! Sukses menyimpan semua data ke {output_filename} ---")
    else:
        print("\n--- Tidak ada data yang berhasil diproses. ---")
    
    
if __name__ == "__main__":
    main()
