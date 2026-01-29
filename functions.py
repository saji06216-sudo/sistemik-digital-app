import pandas as pd
from datetime import datetime
import os

def hitung_harga(tipe_web, fitur_list):
    # Harga Dasar
    prices = {
        "Sistem Kasir Web": 3000000,
        "Booking System": 4500000,
        "Dashboard Data AI": 7000000
    }
    
    total = prices.get(tipe_web, 0)
    
    # Biaya Per Fitur
    if "Login User" in fitur_list: total += 1000000
    if "Notifikasi WA" in fitur_list: total += 500000
    if "Export PDF" in fitur_list: total += 800000
    
    return total

def simpan_data(nama, whatsapp, tipe, fitur, total):
    file_path = 'database/leads.csv'
    data = {
        "Tanggal": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Nama": [nama],
        "WhatsApp": [whatsapp],
        "Tipe": [tipe],
        "Fitur": [", ".join(fitur)],
        "Total Estimasi": [total]
    }
    df = pd.DataFrame(data)
    
    # Simpan ke CSV (Tambah data baru tanpa menghapus yang lama)
    if not os.path.isfile(file_path):
        df.to_csv(file_path, index=False)
    else:
        df.to_csv(file_path, mode='a', header=False, index=False)