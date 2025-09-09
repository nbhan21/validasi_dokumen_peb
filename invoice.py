import re 
from transformers import pipeline
from PIL import Image
import warnings

# Mengabaikan peringatan
warnings.filterwarnings("ignore")


# Membuat pipeline
print("Membuat pipeline...")
qa_pipeline = pipeline("document-question-answering", model="impira/layoutlm-document-qa")
print("Pipeline berhasil dibuat.")

def extract_invoice_info(file_path: str):
    try:
        Image.open(file_path)
    except FileNotFoundError:
        return {"error": f"File tidak ditemukan di path: {file_path}"}
    except Exception as e:
        return {"error": f"Gagal membuka file gambar: {e}"}

    questions = {
        "nomor_invoice": "What is the invoice number?",
        "total_harga": "What is the total amount?",
        "mata_uang": "Is there a currency unit? If so, please state it."
    }

    results = {}
    print("\nMemulai proses ekstraksi pada dokumen...")

    for key, question in questions.items():
        try:
            answer = qa_pipeline(image=file_path, question=question)
            results[key] = answer[0]['answer'] if answer else "Tidak ditemukan"
        except Exception as e:
            results[key] = f"Error saat memproses: {e}"

    return results

# GANTI DENGAN PATH FILE INVOICE ANDA
invoice_file_path = "D:/!Tugas Kuliah/!PKL/!project/Image Processing/FIX_PEB/test/3bc5bb516a16cb62b59732276fae3982xxx_page_1.png"

extracted_data = extract_invoice_info(invoice_file_path)

# Tampilkan hasil akhir
print("\n--- ✅ Hasil Ekstraksi Final ---")
if "error" in extracted_data:
    print(f"Terjadi kesalahan: {extracted_data['error']}")
else:
    print(f"Nomor Invoice : {extracted_data.get('nomor_invoice', 'N/A')}")
    print(f"Total Harga   : {extracted_data.get('total_harga', 'N/A')}")
    print(f"Mata Uang     : {extracted_data.get('mata_uang', 'N/A')}")
print("--------------------------------\n")