import re

class SectionBase:
    def __init__(self, page, bbox):
        self.page = page
        self.bbox = bbox

    def extract_text(self):
        cropped = self.page.crop(self.bbox)
        return cropped.extract_text() or ""

    def parse(self):
        raise NotImplementedError("Subclasses should implement this!")

# CLASS_HEADER
class HeaderParser(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "A1. Kantor Pabean Pemuatan": r"1\.\s*Kantor\s+Pabean\s+Pemuatan\s*:?\s*(.*)\s(?=2)",
            "A2. Nomor Pengajuan": r"2\.\s*Nomor\s+Pengajuan\s*[:：]?\s*(.*)(?=B\.)",
            "B. Jenis Ekspor": r"B\.\s*JENIS\s+EKSPOR\s*[:：]?\s*(.*)\s+C\.",
            "C. Kategori Ekspor": r"C\.\s*KATEGORI\s+EKSPOR\s*[:：]?\s*(.*)\s+D\.",
            "D. Cara Perdagangan": r"D\.\s*CARA\s+PERDAGANGAN\s*[:：]?\s*(.*)\s+E\.",
            "E. Cara Pembayaran": r"E\.\s*CARA\s+PEMBAYARAN\s*[:：]?\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            if match:
                # Membersihkan teks dari baris baru dan spasi berlebih
                cleaned_text = ' '.join(match.group(1).split()).strip()
                result[key] = cleaned_text
        return result

class HeaderParser2016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "Nomor Pengajuan": r"Nomor\s+Pengajuan\s*:?\s*(.*)\s(?=A)",            
            "A1. Kantor Pabean Pemuatan": r"Kantor\s+Pabean\s+Pemuatan\s*:?\s*(.*)\s(?=2)",
            "A2. Kantor Pabean Ekspor": r"Kantor\s+Pabean\s+Ekspor\s*:?\s*(.*)\s(?=B)",            
            "B. Jenis Ekspor": r"JENIS\s+EKSPOR\s*:?\s*(.*)\s(?=C\.)",
            "C. Kategori Ekspor": r"KATEGORI\s+EKSPOR\s*:?\s*(.*)\s(?=D)",
            "D. Cara Perdagangan": r"CARA\s+PERDAGANGAN\s*:?\s*(.*)\s(?=E)",
            "E. Cara Pembayaran": r"CARA\s+PEMBAYARAN\s*:?\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class HeaderParser2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "Nomor Pengajuan": r"Nomor Pengajuan\s*:\s*(.*?)(?=A\.\s*KANTOR PABEAN)",
            "A1. Kantor Pabean Pemuatan": r"1\.\s*Kantor Pabean Pemuatan\s*:\s*(.*?)(?=2\.\s*Kantor Pabean Ekspor)",
            "A2. Kantor Pabean Ekspor": r"2\.\s*Kantor Pabean Ekspor\s*:\s*(.*?)(?=B\.\s*JENIS EKSPOR)",
            "B. Jenis Ekspor": r"B\.\s*JENIS EKSPOR\s*:\s*(.*?)(?=C\.\s*KATEGORI EKSPOR)",
            "C. Kategori Ekspor": r"C\.\s*KATEGORI EKSPOR\s*:\s*(.*?)(?=D\.\s*CARA PERDAGANGAN)",
            "D. Cara Perdagangan": r"D\.\s*CARA PERDAGANGAN\s*:\s*(.*?)(?=E\.\s*CARA PEMBAYARAN)",
            "E. Cara Pembayaran": r"E\.\s*CARA PEMBAYARAN\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class HeaderParser2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "Nomor Pengajuan": r"Nomor Pengajuan\s*:\s*(.*?)(?=A\.\s*KANTOR PABEAN)",
            "A1. Kantor Pabean Pemuatan": r"1\.\s*Kantor Pabean Pemuatan\s*:\s*(.*?)(?=2\.\s*Kantor Pabean Ekspor)",
            "A2. Kantor Pabean Ekspor": r"2\.\s*Kantor Pabean Ekspor\s*:\s*(.*?)(?=B\.\s*JENIS EKSPOR)",
            "B. Jenis Ekspor": r"B\.\s*JENIS EKSPOR\s*:\s*(.*?)(?=C\.\s*KATEGORI EKSPOR)",
            "C. Kategori Ekspor": r"C\.\s*KATEGORI EKSPOR\s*:\s*(.*?)(?=D\.\s*CARA PERDAGANGAN)",
            "D. Cara Perdagangan": r"D\.\s*CARA PERDAGANGAN\s*:\s*(.*?)(?=E\.\s*CARA PEMBAYARAN)",
            "E. Cara Pembayaran": r"E\.\s*CARA PEMBAYARAN\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class HeaderParser2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "Nomor Pengajuan": r"Nomor Pengajuan\s*:\s*(.*)(?=A\.\s*Kantor Pengawas)",
            "A. Kantor Pengawas": r"A\.\s*Kantor Pengawas\s*:\s*(.*)(?=B\.\s*Kantor Pabean Pemuatan)",
            "B. Kantor Pabean Pemuatan": r"B\.\s*Kantor Pabean Pemuatan\s*:\s*(.*)(?=C\.\s*Jenis Ekspor)",
            "C. Jenis Ekspor": r"C\.\s*Jenis Ekspor\s*:\s*(.*)(?=D\.\s*Kategori Ekspor)",
            "D. Kategori Ekspor": r"D\.\s*Kategori Ekspor\s*:\s*(.*)(?=E\.\s*CARA PERDAGANGAN)",
            "E. Cara Perdagangan": r"E\.\s*Cara Perdagangan\s*:\s*(.*)(?=F\.\s*Cara Pembayaran)",
            "F. Cara Pembayaran": r"F\.\s*Cara Pembayaran\s*:\s*(.*)(?=G\.\s*Jenis BC 3\.3)",
            "G. Jenis BC 3.3": r"G\.\s*Jenis BC 3\.3\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_BEA_CUKAI
class BeaDanCukai1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "H1. Nomor Pendaftaran": r"Pendaftaran\s*:\s*(.*)(?=Tanggal)",
            "H1. Tanggal": r"Tanggal\s*:\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class BeaDanCukai12016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "H1. Nomor Pendaftaran": r"Pendaftaran\s*(\d+)\s(?=Tanggal)",
            "H1. Tanggal": r"Tanggal\s*:\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class BeaDanCukai12022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "H1. Nomor Pendaftaran": r"Nomor Pendaftaran\s*(.*)(?=Tanggal)",
            "H1. Tanggal": r"Tanggal\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class BeaDanCukai12022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "H1. Nomor Pendaftaran": r"Nomor Pendaftaran\s*(.*)(?=Tanggal)",
            "H1. Tanggal": r"Tanggal\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class BeaDanCukai12022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "Nomor Pendaftaran": r"Nomor\s*:\s*(.*)(?=Tanggal)",
            "Tanggal Pendaftaran": r"Tanggal\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class BeaDanCukai2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "H2. Nomor BC 1.1": r"Nomor BC 1\.1\s*:\s*(.*)(?=Tanggal)",
            "H2. Tanggal": r"Tanggal\s*:\s*(.*)(?=\s*Pos\/Sub Pos)",
            "H2. Pos/Sub Pos": r"Pos\s*:\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class BeaDanCukai22016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "H2. Nomor BC 1.1": r"Nomor BC 1\.1\s*:\s*(.*)(?=Tanggal)",
            "H2. Tanggal": r"Tanggal\s*:\s*(.*?)",
            "H2. Pos/Sub Pos": r"Pos\s*:\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class BeaDanCukai22022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "H2. Nomor BC 1.1": r"Nomor BC\s*1\.1\s*(.*?)(?=Tanggal)",
            "H2. Tanggal": r"Tanggal\s*:\s*(.*)(?=\s*Pos\/Sub Pos)",
            "H2. Pos/Sub Pos": r"Pos\/\s*Sub Pos\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class BeaDanCukai22022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "H2. Nomor BC 1.1": r"Nomor BC\s*1\.1\s*(.*?)(?=Tanggal)",
            "H2. Tanggal": r"Tanggal\s*:\s*(.*)(?=\s*Pos\/Sub Pos)",
            "H2. Pos/Sub Pos": r"Pos\/\s*Sub Pos\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class BeaDanCukai22022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "Nomor Bukti Pembayaran": r"Nomor\s*:\s*(.*?)(?=Tanggal)",
            "Tanggal Bukti Pembayaran": r"Tanggal\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_EKSPORTIR
class EksportirParser(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "1. Identitas": r"1\.\s*Identitas\s*[:：]?\s*(.*)",
            "2. Nama": r"2\.\s*Nama\s*[:：]?\s*(.*)",
            "3. Alamat": r"3\.\s*Alamat\s*[:：]?\s*(.*)",
            "4. NIPER": r"4\.\s*NIPER\s*[:：]?\s*(.*)(?=5\.\sStatus)",
            "5. Status": r"5\.\s*Status\s*[:：]?\s*(.*)",
            "6. No. & Tgl. TDP": r"6\.\s*No\.\s*&\s*Tgl\.\s*TDP\s*[:：]?\s*(.*?)\s*Tgl\.\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if match:
                result[key] = " | ".join([g.strip() for g in match.groups()]) if match.groups() else match.group(1).strip('\n')[0]
            else:
                result[key] = None
        return result
    
class EksportirParser2016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "1. Identitas": r"Identitas\s*:?\s*(.*)",
            "2. Nama": r"Nama\s*:?\s*(.*)",
            "3. Alamat": r"Alamat\s*:?\s*(.*)\s*(?=4\.)",
            "4. NIPER": r"NIPER\s*:?\s*(.*)(?=5\.\sStatus)",
            "5. Status": r"Status\s*:?\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class EksportirParser2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "1. Identitas": r"Identitas\s*:\s*(.*?)(?=2\.\s*Nama)",
            "2. Nama Eksportir": r"Nama\s*:\s*(.*?)(?=3\.\s*Alamat)",
            "3. Alamat Eksportir": r"Alamat\s*:\s*(.*?)(?=4\.\s*Status)",
            "4. Status": r"Status\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class EksportirParser2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "1. Identitas": r"Identitas\s*:\s*(.*?)(?=2\.\s*Nama)",
            "2. Nama Eksportir": r"Nama\s*:\s*(.*?)(?=3\.\s*Alamat)",
            "3. Alamat Eksportir": r"Alamat\s*:\s*(.*?)(?=4\.\s*Status)",
            "4. Status": r"Status\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class EksportirParser2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "1. Identitas": r"Identitas\s*:\s*(.*)(?=2\.\s*Nama)",
            "2. Nama Eksportir": r"Nama\s*:\s*(.*)(?=3\.\s*Alamat)",
            "3. Alamat Eksportir": r"Alamat\s*:\s*(.*)(?=4\.\s*NIPER)",
            "4. NIPER Eksportir": r"NIPER\s*:\s*(.*)(?=5\.\s*Status)",
            "5. Status Eksportir": r"Status\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_PEMILIK
class Pemilik2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "5. Identitas Pemilik": r"Identitas\s*:\s*(.*?)(?=6\.\s*Nama)",
            "6. Nama Pemilik": r"Nama\s*:\s*(.*?)(?=7\.\s*Alamat)",
            "7. Alamat Pemilik": r"Alamat\s*:\s*(.*)"      
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class Pemilik2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "5. Identitas Pemilik": r"Identitas\s*:\s*(.*?)(?=6\.\s*Nama)",
            "6. Nama Pemilik": r"Nama\s*:\s*(.*?)(?=7\.\s*Alamat)",
            "7. Alamat Pemilik": r"Alamat\s*:\s*(.*)"      
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class Pemilik2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "6. Identitas Pemilik": r"Identitas\s*:\s*(.*)(?=7\.\s*Nama)",
            "7. Nama Pemilik": r"Nama\s*:\s*(.*)(?=8\.\s*Alamat)",
            "8. Alamat Pemilik": r"Alamat\s*:\s*(.*)(?=9\.\s*NIPER)",
            "9. NIPER Pemilik": r"NIPER\s*:\s*(.*)(?=10\.\s*Status)",
            "10. Status Pemilik": r"Status\s*:\s*(.*)"     
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_PENERIMA
class Penerima(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "7. Nama Penerima": r"7\.\s*Nama\s*[:：]?\s*(.*)",
            "8. Alamat Penerima": r"8\.\s*Alamat\s*[:：]?\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = ' '.join(match.group(1).split()) if match else None
        return result

class Penerima2016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "9. Nama Penerima": r"Nama\s*:?\s*(.*)",
            "10. Alamat Penerima": r"Alamat\s*:?\s*(.*)",
            "11. Negara": r"Negara\s*:?\s*(.*)"            
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class Penerima2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "11. Nama Penerima": r"Nama\s*:\s*(.*?)(?=12\.\s*Alamat)",
            "12. Alamat Penerima": r"Alamat\s*:\s*(.*?)(?=13\.\s*Negara)",
            "13. Negara Penerima": r"Negara\s*:\s*(.*)"         
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class Penerima2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "11. Nama Penerima": r"Nama\s*:\s*(.*?)(?=12\.\s*Alamat)",
            "12. Alamat Penerima": r"Alamat\s*:\s*(.*?)(?=13\.\s*Negara)",
            "13. Negara Penerima": r"Negara\s*:\s*(.*)"         
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class Penerima2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "14. Nama Penerima": r"Nama\s*:\s*(.*)(?=15\.\s*Alamat)",
            "15. Alamat Penerima": r"Alamat\s*:\s*(.*)(?=16\.\s*Negara)",
            "16. Negara Penerima": r"Negara\s*:\s*(.*)"      
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_PPJK
class PPJK(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "9. NPWP PPJK": r"9\.\s*NPWP\s*[:：]?\s*(.*)",
            "10. Nama PPJK": r"10\.\s*Nama\s*[:：]?\s*(.*)",
            "11. Alamat PPJK": r"11\.\s*Alamat\s*[:：]?\s*(.*)",
            "12. Nomor Pokok PPJK": r"12\.\s*Nomor Pokok PPJK\s*[:：]?\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = ' '.join(match.group(1).split()) if match else None
        return result

class PPJK2016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "6. NPWP": r"NPWP\s*:?\s*(.*)(?=7)",
            "7. Nama": r"Nama\s*:?\s*(.*)(?=8)",
            "8. Alamat": r"Alamat\s*:?\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class PPJK2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "8. NPWP": r"NPWP\s*:\s*(.*?)(?=9\.\s*Nama)",
            "9. Nama PPJK": r"Nama\s*:\s*(.*?)(?=10\.\s*Alamat)",
            "10. Alamat PPJK": r"Alamat\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class PPJK2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "8. NPWP": r"NPWP\s*:\s*(.*?)(?=9\.\s*Nama)",
            "9. Nama PPJK": r"Nama\s*:\s*(.*?)(?=10\.\s*Alamat)",
            "10. Alamat PPJK": r"Alamat\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class PPJK2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "11. NPWP": r"NPWP\s*:\s*(.*)(?=12\.\s*Nama)",
            "12. Nama PPJK": r"Nama\s*:\s*(.*)(?=13\.\s*Alamat)",
            "13. Alamat PPJK": r"Alamat\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_PEMBELI
class Pembeli2016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
            "12. Nama Pembeli": r"Nama\s*:?\s*(.*)",
            "13. Alamat Pembeli": r"Alamat\s*:?\s*(.*)",
            "14. Negara": r"Negara\s*:?\s*(.*)"            
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class Pembeli2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "14. Nama Pembeli": r"Nama\s*:\s*(.*?)(?=15\.\s*Alamat)",
            "15. Alamat Pembeli": r"Alamat\s*:\s*(.*?)(?=16\.\s*Negara)",
            "16. Negara Pembeli": r"Negara\s*:\s*(.*)"         
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class Pembeli2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "14. Nama Pembeli": r"Nama\s*:\s*(.*?)(?=15\.\s*Alamat)",
            "15. Alamat Pembeli": r"Alamat\s*:\s*(.*?)(?=16\.\s*Negara)",
            "16. Negara Pembeli": r"Negara\s*:\s*(.*)"         
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class Pembeli2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""        
        patterns = {
            "17. Nama Pembeli": r"Nama\s*:\s*(.*)(?=18\.\s*Alamat)",
            "18. Alamat Pembeli": r"Alamat\s*:\s*(.*)(?=19\.\s*Negara)",
            "19. Negara Pembeli": r"Negara\s*:\s*(.*)(?=DATA PENGANGKUTAN)",
            "43. Jumlah Peti Kemas": r"Jumlah Peti Kemas\s*:\s*(.*)(?=44\.\s*Nomor\,\s*Ukuran dan Status Peti Kemas)",
            "44. Nomor, Ukuran dan Status Peti Kemas": r"Nomor,\s*Ukuran dan Status Peti Kemas\s*:\s*(.*)"      
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_DATA_PENGANGKUTAN
class DataPengangkutan(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
          "13. Cara Pengangkutan": r"13\.\s*Cara\s+Pengangkutan\s*[:：]?\s*(.*)",
          "14. Nama Sarana Pegangkut": r"14\.\s*Nama\s+Sarana\s+Pegangkut\s*[:：]?\s*(.*)",
          "15. No. Pengangkut (Voy/Flight/Nopol)": r"15\.\s*No\.\s*Pengangkut\s*\(Voy\/Flight\/Nopol\)\s*[:：]?\s*(.*)",
          "16. Bendera Sarana Pengangkut": r"16\.\s*Bendera\s+Sarana\s+Pengangkut\s*[:：]?\s*(.*)",
          "17. Tanggal Perkiraan Ekspor": r"17\.\s*Tanggal\s+Perkiraan\s+Ekspor\s*[:：]?\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class DataPengangkutan2016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
          "15. Cara Pengangkutan": r"Cara\s+Pengangkutan\s*:?\s*(.*)",
          "16. Nama Sarana Pegangkut": r"Sarana\s+Pengangkut\s*:?\s*(.*)",
          "17. No. Pengangkut (Voy/Flight/Nopol)": r"Nopol\)\s*:?\s*(.*)",
          "18. Tanggal Perkiraan Ekspor": r"Perkiraan\s+Ekspor\s*:?\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result

class DataPengangkutan2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "17. Cara Pengangkutan": r"Cara Pengangkutan\s*:\s*(.*?)(?=18\.\s*Nama)",
            "18. Nama & Bendera Sarana Pengangkut": r"Nama\s*&\s*Bendera Sarana Pengangkut\s*:\s*(.*?)(?=19\.\s*No)",
            "19. Nomor Pengangkut": r"No\.\s*Pengangkut.*?\s*:\s*(.*?)(?=20\.\s*Tanggal Perkiraan Ekspor)",
            "20. Tanggal Perkiraan Ekspor": r"Tanggal Perkiraan Ekspor\s*:\s*(.*?)(?=DOKUMEN PELENGKAP PABEAN)",
            "27. Nomor & Tgl Invoice": r"Nomor\s*&\s*Tgl Invoice\s*:\s*(.*?)(?=28\.\s*Nomor\s*&\s*Tgl Packing)",
            "28. Nomor & Tgl Packing": r"Nomor\s*&\s*Tgl Packing\s*:\s*(.*?)(?=29\.\s*Jenis)",
            "29. Jenis, Nomor & Tgl. Dokumen Lainnya": r"Jenis,\s*No\s*&\s*Tgl Dok\.\s*Lainnya\s*:\s*(.*?)(?=Kantor Bea Cukai Pendaftaran)",
            "Kantor Bea Cukai Pendaftaran": r"Kantor Bea Cukai Pendaftaran CK-5\s*:\s*(.*?)(?=DATA TRANSAKSI EKSPOR)",
            "39. Jumlah Peti Kemas": r"Jumlah Peti Kemas\s*:\s*(.*?)(?=40\.\s*Nomor)",
            "40. Nomor, Ukuran, dan": r"Nomor\,\s*Ukuran dan\s*:\s*(.*)(?=Status peti Kemas)",
            "Status peti Kemas": r"Status peti Kemas\s*:\s*(.*)(?=DATA BARANG EKSPOR)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class DataPengangkutan2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "17. Cara Pengangkutan": r"Cara Pengangkutan\s*:\s*(.*?)(?=18\.\s*Nama)",
            "18. Nama & Bendera Sarana Pengangkut": r"Nama\s*&\s*Bendera Sarana Pengangkut\s*:\s*(.*?)(?=19\.\s*No)",
            "19. Nomor Pengangkut": r"No\.\s*Pengangkut.*?\s*:\s*(.*?)(?=20\.\s*Tanggal Perkiraan Ekspor)",
            "20. Tanggal Perkiraan Ekspor": r"Tanggal Perkiraan Ekspor\s*:\s*(.*?)(?=DOKUMEN PELENGKAP PABEAN)",
            "27. No & Tgl Invoice": r"No\s*&\s*Tgl Invoice\s*:\s*(.*?)(?=28\.\s*Nomor\s*&\s*Tgl Packing)",
            "28. No & Tgl Packing List": r"No\s*&\s*Tgl Packing List\s*:\s*(.*?)(?=29\.\s*Jenis)",
            "29. Jenis, Nomor & Tgl. Dokumen Lainnya": r"Jenis,\s*No\s*&\s*Tgl Dok\.\s*Lainnya\s*:\s*(.*?)(?=Kantor Bea Cukai Pendaftaran)",
            "Kantor Bea Cukai Pendaftaran": r"Kantor Bea Cukai Pendaftaran CK-5\s*:\s*(.*?)(?=DATA TRANSAKSI EKSPOR)",
            "39. Jumlah Peti Kemas": r"Jumlah Peti Kemas\s*:\s*(.*?)(?=40\.\s*Nomor)",
            "40. No, Ukuran, & Satus Peti Kemas": r"No\,\s*Ukuran\s*&\s*Status Peti Kemas\s*:\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class DataPengangkutan2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
           "36. Cara Pengangkutan": r"Cara Pengangkutan\s*:\s*(.*)(?=40\.\s*Pelabuhan\/Tempat Muat)",
           "37. Sarana Pengangkut": r"37\.\s*Sarana Pengangkut\s*:\s*(.*)(?=41\.\s*Pelabuhan Bongkar)",
           "38. No. Pengangkut": r"No\.\s*Pengangkut\s*:\s*(.*)(?=42\.\s*Pelabuhan Tujuan)",
           "39. Perkiraan Tanggal Pemuatan": r"Perkiraan Tanggal Pemuatan\s*:\s*(.*)",
           "40. Pelabuhan/Tempat Muat": r"Pelabuhan\s*/\s*Tempat Muat\s*:\s*(.*)(?=37\.\s*Sarana Pengangkut)",
           "41. Pelabuhan Bongkar": r"Pelabuhan Bongkar\s*:\s*(.*)(?=38\.\s*No\.\s*Pengangkut)",
           "42. Pelabuhan Tujuan": r"Pelabuhan Tujuan\s*:\s*(.*)(?=39\.\s*Perkiraan Tanggal Pemuatan)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_DATA_PELABUHAN
class DataPelabuhan(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
          "18. Pelabuhan Muat Asal": r"Pelabuhan Muat Asal\s*:\s*(.*)(?=19\.\s*Pelabuhan\/?\s*Tempat Muat Ekspor)",
          "19. Pelabuhan/Tempat Muat Ekspor": r"Tempat Muat Ekspor\s*:\s*(.*)(?=20\.)",
          "20. Pelabuhan Transit LN": r"Pelabuhan Transit LN\s*:\s*(.*)(?=21\.)",
          "21. Pelabuhan Bongkat": r"Pelabuhan Bongkar\s*:\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class DataPelabuhan2016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
          "19. Pel. Muat Asal": r"Muat\s+Asal\s*:\s*(.*)(?=20)",
          "20. Pel. /Tempat Muat Ekspor": r"Tempat Muat Ekspor\s*:\s*(.*)(?=21)",
          "21. Pel. Bongkar": r"Pel\.\s+Bongkar\s*:\s*(.*)(?=22)",
          "22. Pel. Tujuan": r"Pel\.\s+Tujuan\s*:\s*(.*)(?=23)",
          "23. Negara Tujuan Ekspor": r"Tujuan Ekspor\s*:\s*(.*)",   
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_PELENGKAP_PABEAN
class DokumenPelengkapPabean(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "22. Nomor & Tgl Invoice": r"Tgl\.?\s*Invoice\s*:\s*(.*)(?=23\.\sJenis)",
          "23. Jenis/Nomor/Tgl Dokumen Pelengkap Pabean": r"Jenis\/?\s*Nomor\/?\s*Tgl\s*Dok Pelengkap Pabean\s*:\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip() if match else None
      return result
  
class DokumenPelengkapPabean2016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "24. Nomor & Tgl Invoice": r"Tgl\.?\s*Invoice\s*:\s*(.*)(?=25)",
          "25. Nomor & Tgl Packing": r"Tgl\.?\s*Packing\s*:\s*(.*)(?=26)",          
          "26. Jenis, No & Tgl Dok. lainnya": r"lainnya\s*:\s*(.*)(?=Kantor)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip() if match else None
      return result

class DokumenPelengkapPabean2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "20. Invoice": r"Invoice\s*:\s*(.*)(?=21\.\s* Packing List)",
            "21. Packing List": r"Packing List\s*:\s*(.*)(?=22\.\s*Dokumen Persyaratan Ekspor)",
            "22. Dokumen Persyaraatan Ekspor": r"Dokumen Persyaratan Ekspor(.*)(?=23\.\s*Dokumen Fasilitas Fiskal di Bidang Ekspor)",
            "23. Dokumen Fasilitas Fiskal di Bidang Ekspor": r"Dokumen Fasilitas Fiskal di Bidang Ekspor(.*)(?=PUSAT LOGISTIK BERIKAT)",
            "24. Nama PLB": r"Nama PLB\s*:\s*(.*)(?=25\.\s*Lokasi)",
            "25. Lokasi/Kode Lokasi": r"Lokasi\/Kode Lokasi\s*:\s*(.*?)(?=26\.\s*Cara Pengangkutan ke PLB)",
            "26. Cara Pengangkutan ke PLB": r"Cara Pengangkutan ke PLB\s*:\s*(.*)(?=27\.\s*Perkiraan Tanggal Pemasukan)",
            "27. Perkiraan Tanggal Pemasukan": r"Perkiraan Tanggal Pemasukan\/Pengeluaran\s*:\s*(.*)(?=DATA PENYERAHAN)",
            "28. Daerah Asal Barang": r"Daerah Asal Barang\s*:\s*(.*)(?=29\.\s*Cara Penyerahan Barang)",
            "29. Cara Penyerahan Barang": r"Cara Penyerahan Barang\s*(.*)(?=DATA TRANSAKSI)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_DATA_TEMPAT_PEMERIKSAAN
class DataTempatPemeriksaan(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "24. Lokasi Pemeriksaan": r"Lokasi\s+Pemeriksaan\s*[:：]\s*(.*)(?=25\.)",
          "25. Kantor Pabean Pemeriksaan": r"Pabean\s+Pemeriksaan\s*[:：]?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip().split('\n')[0] if match else None
      return result

class DataTempatPemeriksaan2016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "27. Lokasi Pemeriksaan": r"Pemeriksaan\s*:\s*(.*)(?=28)",
          "28. Kantor Pabean Pemeriksaan": r"Pabean Pemeriksaan\s*:\s*(.*)(?=29)",
          "29. Gudang PLB": r"Gudang PLB\s*:\s*(.*)(?=result)",
          "30. Cara Penyerahan Barang": r"Penyerahan\s+Barang\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip() if match else None
      return result

class DataTempatPemeriksaan2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "21. Pelabuhan Muat Asal": r"Pel\.\s*Muat Asal\s*:\s*(.*?)(?=22\.\s*Pel)",
            "22. Pelabuhan Muat Ekspor": r"Pel\./Tempat Muat Ekspor\s*:\s*(.*?)(?=23\.\s*Tmpt)",
            "23. Tempat Penimbunan": r"Tmpt\.\s*Penimbunan\s*:\s*(.*?)(?=24\.\s*Pel)",
            "24. Pelabuhan Bongkar": r"Pel\.\s*Bongkar\s*:\s*(.*?)(?=25\.\s*Pel)",
            "25. Pelabuhan Tujuan": r"Pel\.\s*Tujuan\s*:\s*(.*?)(?=26\.\s*Negara Tujuan Ekspor)",
            "26. Negara Tujuan Ekspor": r"Negara Tujuan Ekspor\s*:\s*(.*?)(?=DATA TEMPAT PEMERIKSAAN)",
            "30. Lokasi Pemeriksaan": r"Lokasi Pemeriksaan\s*:\s*(.*?)(?=31\.\s*Kantor Pabean Pemeriksaan)",
            "31. Kantor Pabean Pemeriksaan": r"Kantor Pabean Pemeriksaan\s*:\s*(.*?)(?=DATA PENYERAHAN)",
            "32. Cara Penyerahan Barang": r"Cara Penyerahan Barang\s*(.*?)(?=36\.\s*Freight)",
            "41. Jumlah, Jenis dan Merek Kemasan": r"Jenis, Jumlah dan Merek Kemasan\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class DataTempatPemeriksaan2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "21. Pelabuhan Muat Asal": r"Pelabuhan Muat Asal\s*:\s*(.*?)(?=22\.\s*Pel)",
            "22. Pelabuhan Muat Ekspor": r"Pelabuhan Muat Ekspor\s*:\s*(.*?)(?=23\.\s*Tempat)",
            "23. Tempat Penimbunan": r"Tempat Penimbunan\s*:\s*(.*?)(?=24\.\s*Pel)",
            "24. Pelabuhan Bongkar": r"Pelabuhan Bongkar\s*:\s*(.*?)(?=25\.\s*Pel)",
            "25. Pelabuhan Tujuan": r"Pelabuhan Tujuan\s*:\s*(.*?)(?=26\.\s*Negara Tujuan Ekspor)",
            "26. Negara Tujuan Ekspor": r"Negara Tujuan Ekspor\s*:\s*(.*?)(?=DATA TEMPAT PEMERIKSAAN)",
            "30. Lokasi Pemeriksaan": r"Lokasi Pemeriksaan\s*:\s*(.*?)(?=31\.\s*Kantor Pabean Pemeriksaan)",
            "31. Kantor Pabean Pemeriksaan": r"Kantor Pabean Pemeriksaan\s*:\s*(.*?)(?=DATA PENYERAHAN)",
            "32. Cara Penyerahan Barang": r"Cara Penyerahan Barang\s*(.*?)(?=36\.\s*Freight)",
            "41. Jumlah, Jenis dan Merek Kemasan": r"Jenis, Jumlah dan Merek Kemasan\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_DATA_PERDAGANGAN
class DataPerdagangan(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "26. Daerah Asal Brg.": r"Daerah\s+Asal\s+Brg.\s*:\s*(.*)",
          "27. Negara Tujuan Ekspor": r"Negara\s+Tujuan\s+Ekspor\s*:\s*(.*)(?=28\.\s*Cara Penyerahan)",
          "28. Cara Penyerahan Barang": r"Cara\s+Penyerahan\s+Barang\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip().split('\n')[0] if match else None
      return result

# CLASS_TRANSAKSI_EKSPOR
class DataTransaksiEkspor(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "29. Bank Devisa Hasil Ekspor": r"Hasil\s+Ekspor\s*[:：]\s*(.*)(?=32\.)",
          "30. Jenis Valuta Asing": r"Valuta\s+Asing\s*[:：]?\s*(.*)(?=33\.)",
          "31. Freight": r"Freight\s*[:：]?\s*(.*)(?=29\.)",
          "32. Asuransi (LN/DN)": r"Asuransi\s+\(LN\/DN\)\s*[:：]?\s*(.*)(?=30\.)",
          "33. FOB": r"FOB\s*:\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip().split('\n')[0] if match else None
      return result

class DataTransaksiEkspor2016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "31. Bank Devisa Hasil Ekspor": r"Hasil Ekspor\s*:\s*(.*)(?=34)",
          "32. Jenis Valuta Asing": r"Valuta Asing\s*:\s*(.*)(?=35)",
          "33. FOB": r"FOB\s*:\s*(.*)(?=36)",
          "34. Freight": r"Freight\s*:\s*(.*)(?=32)",
          "35. Asuransi (LN/DN)": r"DN\)\s*:\s*(.*)(?=33)",
          "36. Nilai Maklon (Jika Ada)": r"Jika Ada\)\s*:\s*(.*)",       
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip().split('\n')[0] if match else None
      return result

class DataTransaksiEkspor2022v1(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "33. Bank Devisa Hasil Ekspor": r"Bank Devisa Hasil Ekspor\s*:\s*(.*?)(?=36\.\s*Freight)",
            "36. Freight": r"Freight\s*:\s*(.*?)(?=34\.\s*Jenis Valuta)",
            "34. Jenis Valuta Asing": r"Jenis Valuta Asing\s*:\s*(.*?)(?=37\.\s*Asuransi)",
            "37. Asuransi": r"Asuransi\s*\(LN/DN\)\s*:\s*(.*?)(?=35\.\s*Nilai Ekspor)",
            "35. Nilai Ekspor": r"Nilai Ekspor\s*:\s*(.*?)(?=38\.\s*Nilai Maklon)",
            "38. Nilai Maklon (Jika Ada)": r"Nilai Maklon\s*\(Jika Ada\)\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class DataTransaksiEkspor2022v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "33. Bank Devisa Hasil Ekspor": r"Bank Devisa Hasil Ekspor\s*:\s*(.*?)(?=36\.\s*Freight)",
            "36. Freight": r"Freight\s*:\s*(.*?)(?=34\.\s*Jenis Valuta)",
            "34. Jenis Valuta": r"Jenis Valuta\s*:\s*(.*?)(?=37\.\s*Asuransi)",
            "37. Asuransi": r"Asuransi\s*\(LN/DN\)\s*:\s*(.*?)(?=35\.\s*Nilai Ekspor)",
            "35. Nilai Ekspor": r"Nilai Ekspor\s*:\s*(.*?)(?=38\.\s*Nilai Maklon)",
            "38. Nilai Maklon (Jika Ada)": r"Nilai Maklon\s*\(Jika Ada\)\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

class DataTransaksiEkspor2022v3(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
        patterns = {
            "30. Bank Devisa Hasil Ekspor": r"Bank Devisa Hasil Ekspor\s*:\s*(.*)(?=31\.\s*Jenis Valuta)",
            "31. Jenis Valuta": r"Jenis Valuta\s*:\s*(.*)(?=32\.\s*Nilai Tukar)",
            "32. Nilai Tukar": r"Nilai Tukar\s*:\s*(.*)(?=33\.\s*Nilai Barang)",
            "33. Nilai Barang": r"Nilai Barang\s*:\s*(.*)(?=34\.\s*FOB)",
            "34. FOB": r"FOB\s*:\s*(.*)(?=35\.\s*Nilai Maklon)",
            "35. Nilai Maklon": r"Nilai Maklon\s*:\s*(.*)(?=40\.\s*Pelabuhan\/Tempat Muat)",
            "45. Jenis, Jumlah dan Merek Kemasan": r"Jenis\,\s*Jumlah dan Merek Kemasan\s*:\s*(.*)"
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
        return result

# CLASS_DATA_PETI_KEMAS
class DataPetiKemas(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "34. Peti Kemas": r"Peti\s+Kemas\s*:\s*(.*)(?=35\.)",
          "35. Status Peti Kemas": r"Status\s+Peti\s+Kemas\s*:\s*(.*)",
          "36. Jumlah Peti Kemas": r"Jumlah\s+Peti\s+Kemas\s*:\s*(.*)",
          "37. Merk dan Nomor Peti Kemas": r"Merk\s+dan\s+Nomor\s+Peti\s+Kemas\s*:\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip().split('\n')[0] if match else None
      return result

class DataPetiKemas2016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "37. Peti Kemas": r"Peti Kemas\s*:\s*(.*)\s(?=38)",
          "38. Status Peti Kemas": r"Ukuran dan\s*:\s*(.*)\s(?=Status)",
          "Status peti Kemas": r"Status peti Kemas\s*:\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip().split('\n')[0] if match else None
      return result

# CLASS_DATA_KEMASAN
class DataKemasan(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "38. Jenis Kemasan": r"Jenis\s+kemasan\s*:?\s*(.*)",
          "39. Jumlah kemasan": r"Jumlah\s+Kemasan\s*:?\s*(.*)",
          "40. Merek Kemasan": r"Merek\s+Kemasan\s*:?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE)
          result[key] = match.group(1).strip().split('\n')[0] if match else None
      return result

class DataKemasan2016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "38. Jenis, Jumlah dan Kemasan": r"Merek Kemasan\s*:\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1).strip() if match else None
      return result

# CLASS_DATA_BARANG_EKSPOR
class DataBarangEkspor(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "41. Volume": r"Volume\s*(.*)(?=42\.\s*Berat Kotor)",
          "42. Berat Kotor (kg)": r"Berat\s+Kotor\s+\(kg\)\s*([\d.]+)",
          "43. Berat Bersih (kg)": r"Berat\s+Bersih\s+\(kg\)\s*([\d.]+)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1) if match else None
      return result

class DataBarangEkspor2016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "40. Berat Kotor (kg)": r"Kotor \(kg\)\s*(.*)(?=41)",
          "41. Berat Bersih (kg)": r"Bersih \(kg\)\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = match.group(1) if match else None
      return result

class DataBarangEkspor2022v1(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
      patterns = {
            "42. Berat Kotor": r"Berat Kotor\s*\(kg\)\s*(.*?)(?=43\.\s*Berat Bersih)",
            "43. Berat Bersih": r"Berat Bersih\s*\(kg\)\s*(.*)"
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DataBarangEkspor2022v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
      patterns = {
            "42. Berat Kotor": r"Berat Kotor\s*\(kg\)\s*(.*?)(?=43\.\s*Berat Bersih)",
            "43. Berat Bersih": r"Berat Bersih\s*\(kg\)\s*(.*)"
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DataBarangEkspor2022v3(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""
      patterns = {
            "46. Berat Kotor": r"Berat Kotor\s*\(kg\)\s*(.*)(?=47\.\s*Berat Bersih)",
            "47. Berat Bersih": r"Berat Bersih\s*\(kg\)\s*(.*)"
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

# CLASS_DBE
class DBE44(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}      
      patterns = {
          "44. No": r"No\.?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE422016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}      
      patterns = {
          "42. No": r"No\.?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE45(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "45. Pos Tarif/HS, uraian jumlah dan jenis barang secara lengkap, merk, tipe, ukuran, spesifikasi lain dan kode barang": r"kode\s+barang\s*:?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE432016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "43. Pos Tarif/HS, uraian jumlah dan jenis barang secara lengkap, merk, tipe, ukuran, spesifikasi lain dan kode barang": r"kode\s+barang\s*:?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE452022v1(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "45. Pos Tarif/HS -Uraian Jenis Barang Secara Lengkap, Merek, Tipe, Ukuran, Kode Barang, Spesifikasi Wajib -Jenis Ekspor ": r"kode barang\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE452022v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "45. Pos Tarif/HS -Uraian Jenis Barang Secara Lengkap, Merek, Tipe, Ukuran, Kode Barang, Spesifikasi Wajib -Jenis Ekspor ": r"kode barang\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE492022v3(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "45. Pos Tarif/HS -Uraian Jenis Barang Secara Lengkap, Merek, Tipe, Ukuran, Kode Barang, Spesifikasi Wajib -Negara Asal Barang ": r"Negara Asal Barang\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE46(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "46. HE barang dan Tarif BK pada tgl pendaftaran": r"pendaftaran\s*?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE442016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "44. HE barang dan Tarif BK pada tanggal pendaftaran": r"pendaftaran\s*?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE472022v1(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "47. Harga Ekspor dan Tarif Bea": r"tanggal pendaftaran\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE472022v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "47. HE barang dan Tarik BK pada tgl pendaftaran": r"pendaftaran\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE512022v3(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "51. Harga Ekspor, Tarif Bea, dan PPh": r"PPh\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE47(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "47. Jumlah & jenis sat., berat bersih (kg), volume (m3)": r"volume\s+\(m3\)\s*?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE452016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "45. Jumlah & jenis sat, Berat Bersih (kg), Volume (m3)": r"Volume\s+\(m3\)\s*?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE482022v1(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "48. Jumlah & Jenis Satuan Barang -Berat Bersih (kg) -Jumlah & Jenis Kemasan": r"Volume\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE482022v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "48. Jumlah & Jenis Satuan Barang -Berat Bersih (kg) -Jumlah & Jenis Kemasan": r"Volume\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE522022v3(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "52. Jumlah & Jenis Satuan Barang -Berat Bersih (kg) -Volume (m3)": r"Volume\s*\(m3\)\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE492022v1(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "49. Negara & Daerah Asal Barang": r" Daerah Asal Barang\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE492022v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "49. Negara & Daerah Asal Barang": r" Daerah Asal Barang\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE48(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "48. – Perizinan Ekspor - Negara Asal Barang": r"Negara\s+Asal\s+Barang\s*?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE462016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "48. – Perizinan Ekspor - Negara Asal Barang": r"Daerah\s+Asal\s+Barang\s*?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE462022v1(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "46. Perizinan Ekspor": r"Ekspor\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE462022v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "46. Perizinan Ekspor": r"Ekspor\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE502022v3(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "50. Keterangan Kode Barang, Persyaratan, Fasilitas, Pemilik, dan No. urut": r"Pemilik\s*\&\s*No\.\s*Urut\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE49(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "49. Jumlah Nilai FOB": r"Jumlah\s+Nilai\s+FOB\s*?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE482016v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      patterns = {
          "48. Jumlah Nilai FOB": r"Nilai\s+FOB\s*?\s*(.*)",
      }
      for key, pattern in patterns.items():
          match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
          result[key] = re.sub(r'\s*\n\s*', ' ', match.group(1).strip()) if match else None
      return result

class DBE512022v1(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "51. Jumlah Nilai FOB": r"FOB\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE512022v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "51. Jumlah Nilai FOB": r"FOB\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

class DBE532022v3(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
          "53. -Nilai Barang, -FOB": r"FOB\s*(.*)",
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result

# CLASS_DATA_PENERIMAAN_NEGARA
class DataPenerimaanNegara(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
          "50. Nilai Tukar Mata Uang": r"Mata\s+Uang\s*[:：]\s*(.*)(?=51\.)",
          "51. Nilai BK dalam Rupiah": r"dalam\s+Rupiah\s*[:：]?\s*(.*)(?=52\.)",
          "52. PNBP": r"PNBP\s*[:：]?\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result
    
class DataPenerimaanNegara2016v2(SectionBase):
    def parse(self):
        text = self.extract_text()
        result = {}
        patterns = {
          "49. Nilai Tukar Mata Uang": r"mata\s+uang\s*:\s*(.*)(?=50\.)",
          "50. Nilai Bea Keluar": r"Bea\s+Keluar\s*:\s*(.*)(?=51\.)",
          "51. Penerimaan Pajak Lainnya": r"Pajak\s+Lainnya\s*:?\s*(.*)",
        }
        for key, pattern in patterns.items():
            match = re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip().split('\n')[0] if match else None
        return result   

class DataPenerimaanNegara2022v1(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
            "52. Nilai Tukar Mata Uang": r"Nilai tukar mata uang\s*:\s*(.*?)(?=53\.\s*Nilai Bea Keluar)",
            "53. Bea Keluar": r"Nilai Bea Keluar\s*:\s*(.*?)(?=54\.\s*PPh Pasal 22 Ekspor)",
            "54. PPh Pasal 22 Ekspor": r"PPh Pasal 22 Ekspor\s*:\s*(.*?)(?=55\.\s*Pungutan Sawit)",
            "55. Pungutan Sawit": r"Pungutan Sawit\s*:\s*(.*)"
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result
  
class DataPenerimaanNegara2022v2(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
            "52. Nilai Tukar Mata Uang": r"Nilai tukar mata uang\s*:\s*(.*?)(?=53\.\s*Nilai Bea Keluar)",
            "53. Bea Keluar": r"Nilai Bea Keluar\s*:\s*(.*?)(?=54\.\s*PPh Pasal 22 Ekspor)",
            "54. PPh Pasal 22 Ekspor": r"PPh Pasal 22 Ekspor\s*:\s*(.*?)(?=55\.\s*Pungutan Sawit)",
            "55. Pungutan Sawit": r"Pungutan Sawit\s*:\s*(.*)"
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result
  
class DataPenerimaanNegara2022v3(SectionBase):
  def parse(self):
      text = self.extract_text()
      result = {}
      clean_text = re.sub(r"\s*\n\s*", " ", text) if text else ""      
      patterns = {
            "54. Bea Keluar": r"Bea Keluar\s*(.*)(?=58\.\s*Jenis Dokumen)",
            "55. PPh": r"PPh\s*(.*)(?=59\.\s*Nomor Pendaftaran)",
            "56. Lainnya": r"Lainnya\s*(.*)(?=60\.\s*Tanggal Pendaftaran)",
            "57. Jummlah": r"Jumlah\s*(.*)",
            "58. Jenis Dokumen": r"Jenis Dokumen\s*(.*)(?=55\.\s*PPh)",
            "59. Nomor Pendaftaran": r"Nomor Pendaftaran\s*(.*)(?=56\.\s*Lainnya)",
            "60. Tanggal Pendaftaran": r"Tanggal Pendaftaran\s*(.*)(?=57\.\s*Jumlah)"
      }
      for key, pattern in patterns.items():
            match = re.search(pattern, clean_text, re.IGNORECASE | re.DOTALL)
            result[key] = match.group(1).strip() if match else None
      return result