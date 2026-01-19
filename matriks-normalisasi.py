import pandas as pd
import numpy as np
import os

# Nama file
file_input = 'data-p3ke-penerima-bansos-tahun-2023.xlsx'
file_output = 'matriks_normalisasi.csv'

def buat_matriks_normalisasi():
    try:
        # 1. Membaca file Excel
        print(f"Membaca file {file_input}...")
        df = pd.read_excel(file_input)
        
        # 2. Ambil 19 wilayah saja
        df_clean = df.iloc[0:19].copy()

        # 3. List 14 Kriteria
        criteria_cols = [
            ' Keluarga Desil 1 ', 'Individu Desil 1', 'Tidak menerima BPNT', 
            'Menerima BPNT', 'Tidak menerima BPUM', 'Menerima BPUM', 
            'Tidak menerima BST', 'Menerima BST', 'Tidak menerima PKH', 
            'Menerima PKH', 'Tidak menerima Sembako', 'Menerima Sembako', 
            'Tidak Dapat Semua Bantuan', 'Dapat Semua Bantuan'
        ]

        # Ambil data angka saja
        data = df_clean[criteria_cols].apply(pd.to_numeric, errors='coerce')

        # 4. PROSES NORMALISASI (p_ij = x_ij / Total Kolom)
        matriks_normalisasi = data / data.sum()

        # 5. Gabungkan kembali dengan kolom nama Kabupaten/kota
        hasil_final = pd.concat([df_clean[['Kabupaten/kota']], matriks_normalisasi], axis=1)

        # 6. EKSPOR KE CSV
        hasil_final.to_csv(file_output, index=False)
        
        print("-" * 30)
        print("MATRIKS NORMALISASI BERHASIL DIBUAT!")
        print(f"File disimpan di: {os.path.abspath(file_output)}")
        print("-" * 30)
        
        # Tampilkan hasil singkat
        print(hasil_final.head())

    except Exception as e:
        print(f"Gagal! Error: {e}")

if __name__ == "__main__":
    buat_matriks_normalisasi()