# format_identifier.py

import re

def identify_format(page):
    """
    Menganalisis halaman PDF untuk mengidentifikasi formatnya.
    Mencoba mengenali format 2016_v2 terlebih dahulu, lalu 2016_v1.
    """
    # 1. Format_2016_v1
    try:
        # Bounding box ini untuk section PPJK pada format 2016_v1
        bbox_ppjk_2016_v1 = (310, 186, 560, 260) 
        
        cropped_text = page.crop(bbox_ppjk_2016_v1).extract_text()
        
        # Gunakan pemeriksaan yang sama
        if cropped_text and "PPJK" in cropped_text and "NPWP" in cropped_text:
            print("Format terdeteksi: format_2016_v1")
            return 'format_2016_v1'
    except Exception as e:
        print(f"Peringatan saat mencoba identifikasi format_2016_v1: {e}")

    # 2. Format_2016_v2
    try:
        # Bounding box ini melingkupi area section PPJK pada format 2016_v2
        bbox_ppjk_2016_v2 = (40, 230, 306, 285)
        
        cropped_text = page.crop(bbox_ppjk_2016_v2).extract_text()
        
        # Periksa apakah teks "PPJK" DAN "NPWP" ada di area tersebut.
        if cropped_text and "PPJK" in cropped_text and "NPWP" in cropped_text:
            print("Format terdeteksi: format_2016_v2")
            return 'format_2016_v2'
    except Exception as e:
        print(f"Peringatan saat mencoba identifikasi format_2016_v2: {e}")

    # 3. Format_2022_v1
    try:
        # Bounding box ini melingkupi area section PEMILIK BARANG
        bbox_pemilik_2022_v1 = (235, 132, 398, 218)
        
        cropped_text = page.crop(bbox_pemilik_2022_v1).extract_text()
        
        # Periksa apakah teks "PEMILIK BARANG" ada di area tersebut
        if cropped_text and "PEMILIK BARANG" in cropped_text:
            print("Format terdeteksi: format_2022_v1")
            return 'format_2022_v1'
    except Exception as e:
        print(f"Peringatan saat mencoba identifikasi format_2022_v1: {e}")

    # 4. Format_2022_v2
    try:
        bbox_eksportir_2022_v2 = (35, 138, 400, 155)

        cropped_text = page.crop(bbox_eksportir_2022_v2).extract_text()
        
        if cropped_text and "EKSPORTIR" in cropped_text and "PEMILIK BARANG"in cropped_text:
            print("Format terdeteksi: format_2022_v2")
            return 'format_2022_v2'
    except Exception as e:
        print(f"Peringatan saat mencoba identifikasi format_2022_v2: {e}")
    
    # 5. Format_2022_v3
    try:
        # Bounding box di area bawah header, tempat section G berada
        bbox_test = (30, 115, 200, 135) 
        cropped_text = page.crop(bbox_test).extract_text()
         
        if cropped_text and "G. Jenis BC 3.3" in cropped_text:
            print("Format terdeteksi: format_2022_v3")
            return 'format_2022_v3'
    except Exception as e:
        print(f"Peringatan saat mencoba identifikasi format_2022_v3: {e}")

    # Fallback jika tidak ada yang cocok
    print("Format tidak dikenali.")
    return None