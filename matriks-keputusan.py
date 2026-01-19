import pandas as pd
import os

# 1. Nama file input dan output
file_input = 'data-p3ke-penerima-bansos-tahun-2023.xlsx'
file_output = 'matriks_keputusan.csv'

def buat_matriks_keputusan():
    try:
        # 2. Membaca file Excel
        print(f"Membaca file {file_input}...")
        df = pd.read_excel(file_input)
        
        # 3. Membersihkan baris (hanya ambil 19 baris awal, tanpa baris 'Jumlah')
        df_clean = df.iloc[0:19].copy()

        # 4. Memilih kolom yang menjadi kriteria (14 kriteria + nama wilayah)
        columns_to_keep = [
            'Kabupaten/kota',
            ' Keluarga Desil 1 ', 'Individu Desil 1', 'Tidak menerima BPNT', 
            'Menerima BPNT', 'Tidak menerima BPUM', 'Menerima BPUM', 
            'Tidak menerima BST', 'Menerima BST', 'Tidak menerima PKH', 
            'Menerima PKH', 'Tidak menerima Sembako', 'Menerima Sembako', 
            'Tidak Dapat Semua Bantuan', 'Dapat Semua Bantuan'
        ]

        # Membuat matriks keputusan
        matriks_keputusan = df_clean[columns_to_keep]

        # 5. Ekspor ke CSV
        matriks_keputusan.to_csv(file_output, index=False)
        
        print("-" * 30)
        print("MATRIKS KEPUTUSAN BERHASIL DIBUAT!")
        print(f"Lokasi file: {os.path.abspath(file_output)}")
        print("-" * 30)
        
        # Menampilkan 5 baris pertama di terminal
        print(matriks_keputusan.head())

    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

if __name__ == "__main__":
    buat_matriks_keputusan()