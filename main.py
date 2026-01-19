import pandas as pd
import numpy as np
import os

# 1. Tentukan Nama File (Pastikan nama file ini sama persis dengan yang ada di folder Anda)
file_name = 'data-p3ke-penerima-bansos-tahun-2023.xlsx' 

# 2. Cek apakah file ada dan baca datanya
try:
    if file_name.endswith('.xlsx'):
        # Membaca file Excel
        df = pd.read_excel(file_name)
    else:
        # Membaca file CSV dengan encoding khusus untuk menghindari UnicodeDecodeError
        df = pd.read_csv(file_name, encoding='latin1')
    
    print("Berhasil membaca file!")
    
    # 3. Pembersihan Data (Hapus baris 'Jumlah' jika ada)
    # Biasanya data Anda ada 19 baris (Kabupaten/Kota)
    df_clean = df.iloc[0:19].copy()

    # 4. Daftar 14 Kriteria (Pastikan spasi nama kolom sama dengan di Excel)
    criteria_cols = [
        ' Keluarga Desil 1 ', 'Individu Desil 1', 'Tidak menerima BPNT', 
        'Menerima BPNT', 'Tidak menerima BPUM', 'Menerima BPUM', 
        'Tidak menerima BST', 'Menerima BST', 'Tidak menerima PKH', 
        'Menerima PKH', 'Tidak menerima Sembako', 'Menerima Sembako', 
        'Tidak Dapat Semua Bantuan', 'Dapat Semua Bantuan'
    ]

    # Konversi kolom kriteria ke angka
    data = df_clean[criteria_cols].apply(pd.to_numeric, errors='coerce')

    # 5. Perhitungan Entropy
    p_ij = data / data.sum()
    m = len(data)
    k = 1 / np.log(m)
    epsilon = 1e-12
    e_j = -k * (p_ij * np.log(p_ij + epsilon)).sum()
    d_j = 1 - e_j
    w_j = d_j / d_j.sum()

    # 6. Hasil Akhir
    hasil_bobot = pd.DataFrame({
        'Kode': [f'C{i+1}' for i in range(len(criteria_cols))],
        'Kriteria': criteria_cols,
        'Bobot_Final': w_j.values,
        'Bobot_Persen': w_j.values * 100
    })

    print("\n--- HASIL BOBOT ENTROPY ---")
    print(hasil_bobot[['Kode', 'Kriteria', 'Bobot_Persen']])

    # 7. Ekspor ke CSV
    hasil_bobot.to_csv('hasil_bobot_final.csv', index=False)
    print("\nFile 'hasil_bobot_final.csv' berhasil dibuat!")

except ImportError:
    print("Error: Library 'openpyxl' belum diinstal. Jalankan 'pip install openpyxl' di terminal.")
except FileNotFoundError:
    print(f"Error: File '{file_name}' tidak ditemukan di folder tersebut.")
except Exception as e:
    print(f"Terjadi kesalahan: {e}")