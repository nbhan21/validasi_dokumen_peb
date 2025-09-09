from transformers import pipeline
from PIL import Image
import warnings
import torch

warnings.filterwarnings("ignore")

print("Memuat model 'document-question-answering'...")
QA_PIPELINE = pipeline(
    "document-question-answering", 
    model="impira/layoutlm-document-qa",
    device= -1
    #0 if torch.cuda.is_available() else -1
)
print("✅ Model berhasil dimuat.")

def _extract_single_page_info(file_path: str, questions: dict):
    """Helper function untuk mengekstrak info dari satu halaman gambar."""
    results = {}
    try:
        image = Image.open(file_path)
        for key, question in questions.items():
            answer = QA_PIPELINE(image=image, question=question)
            results[key] = answer[0]['answer'] if answer else "Tidak Ditemukan"
    except Exception as e:
        print(f"Error saat memproses halaman {file_path}: {e}")
        for key in questions: results[key] = "Error"
    return results

def extract_multipage_invoice_info(page_paths: list):
    """
    Mengekstrak informasi dari satu atau lebih halaman invoice.

    Args:
        page_paths (list): List berisi path ke semua halaman gambar invoice.

    Returns:
        dict: Dictionary gabungan berisi informasi yang diekstrak.
    """
    questions = {
        "nomor_invoice": "What is the invoice number?",
        "total_harga": "What is the final total amount?",
        "mata_uang": "Is there a currency unit? If so, please state it."
    }
    
    final_results = {key: "Tidak Ditemukan" for key in questions}
    
    # Iterasi pada setiap halaman
    for path in page_paths:
        page_results = _extract_single_page_info(path, questions)
        
        # Logika penggabungan cerdas
        for key, value in page_results.items():
            # Ambil jawaban pertama yang BUKAN "Tidak Ditemukan" atau error
            if final_results[key] == "Tidak Ditemukan" and value not in ["Tidak Ditemukan", "Error"]:
                final_results[key] = value

    return final_results