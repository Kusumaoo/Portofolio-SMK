# Program Kategori Kelompok Usia Pengguna
usia = int(input("Masukkan umur Anda: "))

# Menentukan kategori berdasarkan usia
if 0 <= usia <= 12:
    kategori = "Anak-anak"
elif 13 <= usia <= 17:
    kategori = "Remaja"
elif usia >= 18:
    kategori = "Dewasa"
else:
    kategori = "Usia tidak valid (negatif)"

print(f"Kategori usia Anda adalah: {kategori}")