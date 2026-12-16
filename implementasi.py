import sqlite3
import pandas as pd

# 1. Koneksi ke database
# Pastikan file 'geofisika.db' ada di folder yang sama dengan script Python Anda
conn = sqlite3.connect("geofisika.db")

# 2. Request data (buat string query)
query = """
SELECT s.nama_survey, s.lokasi, d.titik_x, d.titik_y, d.amplitudo, d.waktu_tiba
FROM Data_Seismik d
JOIN survey s ON d.id_survey = s.id_survey;
"""

# 3. Eksekusi query dan muat ke DataFrame
df = pd.read_sql_query(query, conn)

# 4. Tutup koneksi
conn.close()

# Tampilkan hasil
print(df.head())
