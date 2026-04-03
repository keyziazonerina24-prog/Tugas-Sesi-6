nama_pelanggan = input("Masukan Nama pelanggan : ")
jumlah_barang_beli = int(input("Masukan jumlah barang yang dibeli : "))
harga_barang = int(input("Masukan harga barang : "))
Status_member = input("Masukan status member (ya/tidak): ")
kode_diskon = input("Masukan kode diskon : ")

# VARIABEL
total = 0
diskon = 0
biaya_pengiriman = 20000
kategori = ""
diskon_tambahan = 0

#Aritmatika
total = jumlah_barang_beli * harga_barang

# diskon jika lebih dari 10 barang
if jumlah_barang_beli > 10:
    diskon = total * 0.05

#Operator Penugasan
total -= diskon
total += biaya_pengiriman

#Operator Perbandingan
if total >= 1000000:
    kategori = "Pembelian Besar"
elif total >= 500000:
    kategori = "Pembelian Sedang"
else:
    kategori = "Pembelian Kecil"

#Operator Logika
if Status_member == "ya" and total > 500000:
    diskon_tambahan = total * 0.1
    total -= diskon_tambahan

#Operator Keanggotaan
kode_valid = ["BUNGACANTIK", "BUNGAKIYOWO", "BUNGAIMOET"]

if kode_diskon in kode_valid:
    total -= 50000
    status_diskon = "Kode diskon valid"
else:
    status_diskon = "Kode diskon tidak valid"

#Operator Identitas
data_pelanggan = nama_pelanggan
data_cache = data_pelanggan

if data_pelanggan is data_cache:
    cek_data = "Data pelanggan sama di memori"
else:
    cek_data = "Data pelanggan berbeda"

#Operator Bitwise
status = 6
izin = 3

bit_and = status & izin
bit_or = status | izin
bit_xor = status ^ izin
shift_kiri = status << 1
shift_kanan = status >> 1

# OUTPUT
print("\n===== HASIL ANALISIS PENJUALAN =====")
print("Nama Pelanggan:", nama_pelanggan)
print("Total Belanja:", total)
print("Kategori Pembelian:", kategori)
print("Status Diskon:", status_diskon)

print("Operasi Bitwise:")
print("AND:", bit_and)
print("OR:", bit_or)
print("XOR:", bit_xor)
print("Shift Kiri:", shift_kiri)
print("Shift Kanan:", shift_kanan)