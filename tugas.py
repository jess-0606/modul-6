import os
import sqlite3
import pandas as pd

folder_script = os.path.dirname(os.path.abspath(__file__))
path_db = os.path.join(folder_script, "geofisika.db")
conn = sqlite3.connect(path_db)

df_bandar_lampung = pd.read_sql_query("SELECT * FROM survey WHERE lokasi = 'Bandar Lampung'", conn)

conn.close()
print(df_bandar_lampung)