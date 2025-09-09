import re

def clean_price(price_str: str) -> float:
    """Membersihkan string harga menjadi float."""
    if not isinstance(price_str, str):
        return 0.0
    cleaned = re.sub(r'[^\d.,]', '', price_str)
    cleaned = cleaned.replace(',', '.')
    try:
        return float(cleaned)
    except (ValueError, TypeError):
        return 0.0

def find_matching_pair(base_filename: str, all_invoice_data: dict) -> dict:
    """
    Mencari data invoice yang cocok dengan menghapus prefix "PEB-" dan "Invoice-".
    """
    # 1. Ambil nama dasar PEB, ubah ke huruf kecil, dan hapus prefix
    base_name = base_filename.lower().split('.')[0]
    match_key = base_name.replace("peb-", "")

    for invoice_filename, invoice_data in all_invoice_data.items():
        # 2. Ambil nama dasar invoice, ubah ke huruf kecil, dan hapus prefix
        invoice_name = invoice_filename.lower().split('.')[0]
        invoice_key = invoice_name.replace("invoice-", "")
        
        # 3. Bandingkan kunci yang sudah bersih
        if match_key == invoice_key:
            return invoice_data  # Kembalikan data jika cocok
            
    return None  # Kembalikan None jika tidak ada pasangan yang ditemukan

def validate_documents(peb_data: dict, invoice_data: dict) -> dict:
    """Membandingkan data dari PEB dan Invoice, lalu mengembalikan hasil validasi."""
    if not peb_data or not invoice_data:
        return {"Status": "ERROR", "Catatan": "Data PEB atau Invoice kosong."}

    # Ambil data mentah terlebih dahulu
    harga_peb_raw = peb_data.get("33. FOB") or peb_data.get("48. Jumlah Nilai FOB") or\
                    peb_data.get("35. Nilai Ekspor") or peb_data.get("49. Jumlah Nilai FOB") or\
                    peb_data.get("51. Jumlah Nilai FOB") or peb_data.get("33. Nilai Barang")
    harga_invoice_raw = invoice_data.get("total_harga")
    
    no_invoice_peb_raw = peb_data.get("22. Nomor & Tgl Invoice") or peb_data.get("24. Nomor & Tgl Invoice") or\
                         peb_data.get("27. Nomor & Tgl Invoice") or peb_data.get("27. No & Tgl Invoice") or \
                         peb_data.get("20. Invoice")
    no_invoice_invoice_raw = invoice_data.get("nomor_invoice", "")
    
    mata_uang_peb_raw = peb_data.get("30. Jenis Valuta Asing") or peb_data.get("32. Jenis Valuta Asing") or\
                        peb_data.get("34. Jenis Valuta Asing") or peb_data.get("34. Jenis Valuta") or \
                        peb_data.get("31. Jenis Valuta")
    mata_uang_invoice_raw = invoice_data.get("mata_uang", "")

    if no_invoice_peb_raw is None:
        no_invoice_peb_raw = ""
    if no_invoice_invoice_raw is None:
        no_invoice_invoice_raw = ""
    if mata_uang_peb_raw is None:
        mata_uang_peb_raw = ""
    if mata_uang_invoice_raw is None:
        mata_uang_invoice_raw

    validation_results = {
        "Status": "Sesuai",
        "Catatan": [],
        "Harga PEB (FOB)": harga_peb_raw,
        "Harga Invoice": harga_invoice_raw,
        "Mata Uang PEB": mata_uang_peb_raw,
        "Mata Uang Invoice": mata_uang_invoice_raw,
        "No. Invoice PEB": no_invoice_peb_raw,
        "No. Invoice di Invoice": no_invoice_invoice_raw
    }

    is_mismatch = False
    mismatch_notes = []

    # 1. Validasi Harga (Krusial, dengan toleransi)
    peb_price = clean_price(harga_peb_raw)
    invoice_price = clean_price(harga_invoice_raw)
    if abs(peb_price - invoice_price) > 1.0: # Toleransi dikembalikan
        is_mismatch = True
        mismatch_notes.append(f"Harga berbeda (PEB: {peb_price}, Invoice: {invoice_price})")

    # 2. Validasi Nomor Invoice (Krusial, dengan cek nilai kosong)
    no_invoice_peb_cleaned = ""
    if no_invoice_peb_raw:
        no_invoice_peb_cleaned = no_invoice_peb_raw.split(" ")[0].strip()
    no_invoice_invoice_cleaned = ""
    if no_invoice_invoice_raw:
        no_invoice_invoice_cleaned = no_invoice_invoice_raw.strip()
    
    if not no_invoice_peb_cleaned or not no_invoice_invoice_cleaned:
        is_mismatch = True
        mismatch_notes.append("No. Invoice tidak ditemukan di salah satu dokumen")
    elif no_invoice_peb_cleaned != no_invoice_invoice_cleaned:
        if not (no_invoice_peb_cleaned in no_invoice_invoice_cleaned or no_invoice_invoice_cleaned in no_invoice_peb_cleaned):
             is_mismatch = True
             mismatch_notes.append("Nomor Invoice berbeda")

    # 3. Validasi Mata Uang (Opsional - Hanya untuk catatan)
    peb_currency = (mata_uang_peb_raw or "").lower()
    invoice_currency = (mata_uang_invoice_raw or "").lower()
    if peb_currency not in invoice_currency and invoice_currency not in peb_currency:
        # Tidak mengubah status 'is_mismatch', hanya menambah catatan
        mismatch_notes.append("Mata Uang berbeda")
    
    # Menentukan Status dan Catatan Final
    if is_mismatch:
        validation_results["Status"] = "Tidak Sesuai"
        validation_results["Catatan"] = "; ".join(mismatch_notes)
    else:
        validation_results["Status"] = "Sesuai"
        validation_results["Catatan"] = "Harga & No. Invoice sesuai."

    return validation_results