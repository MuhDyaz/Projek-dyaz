import numpy as np

# Data: Luas tanah (meter persegi)
luas = np.array([50, 60, 70, 80, 90])
# Data: Harga rumah (dalam jutaan)
harga = np.array([500, 600, 700, 800, 900])

print("--- AI Penebak Harga Ready ---")
tanya = float(input("Masukkan luas tanah yang mau ditebak harganya: "))

# Logika AI sederhana: Mencari pola (Luas x 10)
hasil = tanya * 10

print(f"Berdasarkan pola data, harga rumah luas {tanya}m adalah: Rp {hasil} Juta")
