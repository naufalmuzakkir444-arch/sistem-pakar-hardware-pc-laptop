# 💻 Sistem Pakar Diagnosis Kerusakan Hardware & Booting Laptop/PC

Proyek Ujian Akhir Semester (UAS) Mata Kuliah **Kecerdasan Buatan (JFF31)**.  
Sistem pakar berbasis aturan (*Rule-Based Expert System*) untuk mendiagnosis gangguan perangkat keras dan kegagalan proses *booting* pada laptop maupun komputer desktop menggunakan metode **Forward Chaining**.

## ✨ Fitur Utama
- **Pemisahan Basis Pengetahuan & Mesin Inferensi:** Seluruh 15 aturan (*IF–THEN*), 14 fakta gejala, 3 kesimpulan antara, dan 6 diagnosis akhir disimpan di file eksternal `rules.json` (tanpa *hardcode* `if-else` di kode mesin inferensi).
- **Inferensi Multi-Langkah (*Multi-Step Chaining*):** Memproses fakta gejala menjadi kesimpulan antara (`KA01`–`KA03`) sebelum menurunkan diagnosis akhir (`H01`–`H06`).
- **Resolusi Konflik:** Menerapkan prioritas **Specificity** (jumlah kondisi premis terbanyak) dan **Rule Order** (urutan kode aturan).
- **Fasilitas Penjelasan (`HOW` & `WHY`):** Menampilkan jejak aturan yang aktif beserta alasan logis dan sumber referensi (`HOW`), serta menjelaskan alasan sistem menanyakan setiap gejala (`WHY`).
- **Manajemen Aturan Dinamis:** Mendukung penambahan aturan baru langsung melalui antarmuka web tanpa mengubah kode program.

## 📂 Struktur Folder
```text
├── app.py                # Antarmuka pengguna berbasis Web (Streamlit)
├── inference_engine.py   # Mesin inferensi generik Forward Chaining & Resolusi Konflik
├── rules.json            # Basis pengetahuan (Fakta, Kesimpulan, Aturan, Sumber)
└── README.md             # Dokumentasi dan panduan menjalankan program
```

## 🚀 Cara Menjalankan Program

### Prasyarat
- Python 3.8 atau versi lebih baru
- Library `streamlit`

### Langkah Instalasi & Eksekusi
1. **Clone repositori atau ekstrak file ZIP proyek ini:**
   ```bash
   git clone <url-repositori-github-kamu>
   cd <nama-folder-proyek>
   ```
2. **Instal library Streamlit:**
   ```bash
   pip install streamlit
   ```
3. **Jalankan aplikasi web:**
   ```bash
   streamlit run app.py
   ```
4. Browser akan terbuka otomatis di alamat `http://localhost:8501`.

## 👤 Identitas Pengembang
- **Nama:** Naufal [Isi Nama Lengkap]
- **NIM:** [Isi NIM]
- **Mata Kuliah:** Kecerdasan Buatan (JFF31)