import os
import pandas as pd
import pdfplumber
import importlib
import time

# Impor dari modul lokal
# Pastikan Anda sudah memindahkan parsers.py menjadi extractors/peb_extractor.py
from extractors.peb_extractor import * 
from extractors.invoice_extractor import extract_multipage_invoice_info, _extract_single_page_info
from validator import find_matching_pair, validate_documents
from format_identifier import identify_format

# Setup path
INPUT_PEB_DIR = os.path.join("input", "pebs")
INPUT_INVOICE_DIR = os.path.join("input", "invoices")
OUTPUT_DIR = "output"                     

def main():
    start_time = time.perf_counter() # <-- TAMBAHAN BARU: Catat waktu mulai
    print("--- Memulai Proses Validasi Dokumen Ekspor ---")

    # 1. Buat folder jika belum ada
    os.makedirs(INPUT_PEB_DIR, exist_ok=True)
    os.makedirs(INPUT_INVOICE_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 2. Ekstraksi semua file Invoice terlebih dahulu
    print("\n--- 📄 Tahap 1: Mengekstrak Semua Data Invoice ---")

    # Pertama, kelompokkan file-file invoice
    invoice_groups = {}
    invoice_files = [f for f in os.listdir(INPUT_INVOICE_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]

    for filename in invoice_files:
        # Mengambil nama dasar file (e.g., '35f263dbb4abbaf99cc0d658ec5bd5bxx')
        base_name = filename.lower().split('_page_')[0]
        
        if base_name not in invoice_groups:
            invoice_groups[base_name] = []
        invoice_groups[base_name].append(os.path.join(INPUT_INVOICE_DIR, filename))

    # Kedua, proses setiap grup invoice
    all_invoice_data = {}
    if not invoice_groups:
        print("⚠️ Peringatan: Tidak ada file invoice di folder 'input/invoices/'.")

    for base_name, page_paths in invoice_groups.items():
        print(f"Memproses invoice '{base_name}' ({len(page_paths)} halaman)...")
        
        # Memanggil fungsi baru untuk multi-halaman
        extracted_data = extract_multipage_invoice_info(page_paths)
        
        # Menentukan nama file representatif (misalnya, yang pertama)
        representative_filename = os.path.basename(page_paths[0])
        extracted_data['filename'] = representative_filename
        
        all_invoice_data[representative_filename] = extracted_data

    print("\n--- 📑 Tahap 2: Mengekstrak Semua Data PEB ---")
    all_peb_data = {}
    unrecognized_peb_count = 0

    # Definisikan semua kelas parser Anda di sini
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

    peb_files = [f for f in os.listdir(INPUT_PEB_DIR) if f.lower().endswith(".pdf")]
    if not peb_files:
        print("Peringatan: Tidak ada file PEB di folder 'input/pebs/'.")

    for filename in peb_files:
        print(f"Memproses PEB: {filename}...")
        file_path = os.path.join(INPUT_PEB_DIR, filename)

        with pdfplumber.open(file_path) as pdf:
            found_page = False
            for page_num, page in enumerate(pdf.pages, 1):
                format_name = identify_format(page)
                if format_name:
                    print(f"   -> Format '{format_name}' ditemukan di halaman {page_num}.")
                    format_module = importlib.import_module(f"formats.{format_name}")
                    bbox_config = format_module.BBOX_CONFIG
                    
                    parsed_data = parse_page_with_config(page, bbox_config, parser_classes)
                    parsed_data["__format_terdeteksi"] = format_name # update untuk sheet
                    parsed_data["__filename"] = parsed_data # update untuk sheet
                    all_peb_data[filename] = parsed_data
                    found_page = True
                    break
            if not found_page:
                print(f"   -> Format tidak dikenali di semua halaman.")
                unrecognized_peb_count += 1            
#        try:
#            with pdfplumber.open(file_path) as pdf:
#                first_page = pdf.pages[0]
#                format_name = identify_format(first_page)
#
#                if not format_name:
#                    print(f"   -> Format tidak dikenali.")
#                    unrecognized_peb_count += 1
#                    continue
#
#                format_module = importlib.import_module(f"formats.{format_name}")
#                bbox_config = format_module.BBOX_CONFIG
#                
#                parsed_data = parse_page_with_config(first_page, bbox_config, parser_classes)
#                parsed_data["__format_terdeteksi"] = format_name # update untuk sheet
#                parsed_data["__filename"] = parsed_data # update untuk sheet
#                
#                all_peb_data[filename] = parsed_data
#                found_page = True # update untuk sheet
#                break # update untuk sheet    


#        except Exception as e:
#            print(f"   -> Terjadi error: {e}")
#            unrecognized_peb_count += 1

    # 4. Validasi Pasangan Dokumen
    print("\n--- 🔍 Tahap 3: Mencocokkan dan Memvalidasi Dokumen ---")
    validation_summary = []
    
    for peb_filename, peb_data in all_peb_data.items():
        matching_invoice = find_matching_pair(peb_filename, all_invoice_data)
        
        result_row = {"File PEB": peb_filename}

        if matching_invoice:
            print(f"Pasangan ditemukan untuk {peb_filename}. Memvalidasi...")
            result_row["File Invoice"] = matching_invoice.get("filename")
            validation_details = validate_documents(peb_data, matching_invoice)
            result_row.update(validation_details)
        else:
            print(f"Pasangan TIDAK DITEMUKAN untuk {peb_filename}.")
            result_row["File Invoice"] = "Tidak Ditemukan"
            result_row["Status"] = "PASANGAN TIDAK DITEMUKAN"
        
        validation_summary.append(result_row)
        
    # 5. Membuat Laporan Excel
    print("\n--- 📊 Tahap 4: Membuat Laporan Excel ---")
    output_path = os.path.join(OUTPUT_DIR, "Laporan_Validasi_Dokumen_Final.xlsx")

    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        # Sheet 1: Ringkasan Validasi
        df_summary = pd.DataFrame(validation_summary)
        df_summary.to_excel(writer, sheet_name="Hasil Validasi", index=False)
        print("Sheet 'Hasil Validasi' berhasil dibuat.")

        # Sheet 2: Data Invoice
        df_invoice = pd.DataFrame(list(all_invoice_data.values()))
        df_invoice.to_excel(writer, sheet_name="Data Invoice", index=False)
        print("Sheet 'Data Invoice' berhasil dibuat.")

        # ★★★ LOGIKA BARU UNTUK MEMBUAT SHEET PEB PER FORMAT ★★★
        
        # Pertama, kelompokkan data PEB berdasarkan formatnya
        peb_data_by_format = {}
        for filename, data in all_peb_data.items():
            # Mengambil format terdeteksi dari hasil parsing
            format_name = data.get("__format_terdeteksi")
            
            # Hanya proses jika format_name ada (tidak None)
            if format_name:
                if format_name not in peb_data_by_format:
                    peb_data_by_format[format_name] = []
                
                data_with_filename = data.copy()
                data_with_filename['__filename'] = filename
                peb_data_by_format[format_name].append(data_with_filename)

        # Kedua, tulis setiap kelompok ke sheet yang terpisah
        for format_name, data_list in peb_data_by_format.items():
            # Nama sheet sekarang diambil langsung dari nama format
            sheet_name = format_name
            print(f"Sheet '{sheet_name}' berhasil dibuat.")
            df_peb_format = pd.DataFrame(data_list)
            df_peb_format.to_excel(writer, sheet_name=sheet_name, index=False)
        
    print(f"\n--- ✅ Selesai! Laporan berhasil disimpan di: {output_path} ---")
    print(f"Jumlah file PEB yang formatnya tidak dikenali: {unrecognized_peb_count}")

    end_time = time.perf_counter() # <-- TAMBAHAN BARU: Catat waktu selesai
    duration = end_time - start_time # <-- TAMBAHAN BARU: Hitung durasi
    menit = duration/60

    print(f"⏱️  Total waktu eksekusi: {menit:.2f} menit.")

def parse_page_with_config(page, bbox_config, parser_classes):
    """Fungsi untuk mem-parsing satu halaman berdasarkan konfigurasi BBox."""
    from collections import OrderedDict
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



if __name__ == "__main__":
    main()