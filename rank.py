import pandas as pd
import numpy as np
import os

# 1. Konfigurasi Nama File
file_input = 'data-p3ke-penerima-bansos-tahun-2023.xlsx'
file_output = 'HASIL_AKHIR_MABAC_PRIORITAS.csv'

def jalankan_spk_mabac():
    try:
        # 2. Membaca Data
        print(f"Memproses file: {file_input}")
        # Gunakan engine='openpyxl' untuk membaca file .xlsx
        df = pd.read_excel(file_input)
        
        # Membersihkan data: Hanya ambil 19 baris pertama (Kabupaten/Kota)
        df_clean = df.iloc[0:19].copy()

        # 3. Definisi 14 Kriteria & Tipe (Benefit/Cost)
        # Benefit = True (Semakin besar nilai, semakin tinggi prioritas/ranking)
        # Cost = False (Semakin kecil nilai, semakin tinggi prioritas/ranking)
        criteria_config = [
            (' Keluarga Desil 1 ', True),
            ('Individu Desil 1', True),
            ('Tidak menerima BPNT', True),
            ('Menerima BPNT', False),
            ('Tidak menerima BPUM', True),
            ('Menerima BPUM', False),
            ('Tidak menerima BST', True),
            ('Menerima BST', False),
            ('Tidak menerima PKH', True),
            ('Menerima PKH', False),
            ('Tidak menerima Sembako', True),
            ('Menerima Sembako', False),
            ('Tidak Dapat Semua Bantuan', True),
            ('Dapat Semua Bantuan', False)
        ]
        
        criteria_cols = [c[0] for c in criteria_config]
        is_benefit = [c[1] for c in criteria_config]

        # Konversi data kriteria ke angka
        data = df_clean[criteria_cols].apply(pd.to_numeric, errors='coerce')

        # --- LANGKAH 1: HITUNG BOBOT ENTROPY ---
        print("Menghitung bobot dengan metode Entropy...")
        p_ij_entropy = data / data.sum()
        m = len(data)
        k_entropy = 1 / np.log(m)
        epsilon = 1e-12
        e_j = -k_entropy * (p_ij_entropy * np.log(p_ij_entropy + epsilon)).sum()
        d_j = 1 - e_j
        weights = d_j / d_j.sum()

        # --- LANGKAH 2: NORMALISASI MABAC ---
        print("Melakukan normalisasi matriks...")
        n_matrix = data.copy().astype(float)
        x_max = data.max()
        x_min = data.min()

        for i, col in enumerate(criteria_cols):
            if is_benefit[i]:
                # Rumus Benefit: (x - min) / (max - min)
                n_matrix[col] = (data[col] - x_min[col]) / (x_max[col] - x_min[col])
            else:
                # Rumus Cost: (x - max) / (min - max)
                n_matrix[col] = (data[col] - x_max[col]) / (x_min[col] - x_max[col])

        # --- LANGKAH 3: MATRIKS TERBOBOT (V) ---
        v_matrix = n_matrix.copy()
        for col in criteria_cols:
            v_matrix[col] = weights[col] * (n_matrix[col] + 1)

        # --- LANGKAH 4: AREA PERBATASAN (G) ---
        g_vector = np.exp(np.log(v_matrix).mean())

        # --- LANGKAH 5: MATRIKS JARAK (Q) ---
        q_matrix = v_matrix - g_vector

        # --- LANGKAH 6: SKOR AKHIR & RANKING ---
        final_scores = q_matrix.sum(axis=1)
        results = pd.DataFrame({
            'Kabupaten/kota': df_clean['Kabupaten/kota'],
            'Skor_MABAC': final_scores
        })
        results['Ranking'] = results['Skor_MABAC'].rank(ascending=False).astype(int)
        results = results.sort_values(by='Ranking')

        # 4. EKSPOR HASIL KE CSV
        results.to_csv(file_output, index=False)
        
        print("-" * 40)
        print("PERHITUNGAN MABAC SELESAI!")
        print(f"Hasil ranking disimpan di: {os.path.abspath(file_output)}")
        print("-" * 40)
        print(results.to_string(index=False))

    except Exception as e:
        print(f"Terjadi Error: {e}")

if __name__ == "__main__":
    jalankan_spk_mabac()