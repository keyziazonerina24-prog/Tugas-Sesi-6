# 1. Klasifikasi Usia
usia = int(input("Masukan Usia : "))
if usia >= 0 and usia <= 12 :
    kategori = "Anak-anak"
elif usia >= 13 and usia <= 17 :
    kategori = "Remaja"
elif usia >= 18 and usia <= 59 :
    kategori = "Dewasa" 
elif usia >= 60 :
    kategori = "Lansia"
else :
    kategori = "Usia Tidak Valid"

print(f"Kategori = {kategori}")


# 2. Harga Tiket Taman Hiburan
def hitung_harga(usia):
    if 0 <= usia <= 12:
        return 10000
    elif 13 <= usia <= 17:
        return 15000
    elif 18 <= usia <= 59:
        return 25000
    else:
        return 0

tiket1 = int(input("Masukan Usia Tiket 1 : "))
tiket2 = int(input("Masukan Usia Tiket 2 : "))
tiket3 = int(input("Masukan Usia Tiket 3 : "))

h1 = hitung_harga(tiket1)
h2 = hitung_harga(tiket2)
h3 = hitung_harga(tiket3)
total = h1 + h2 + h3

print(f"Harga Tiket 1: Rp {h1}")
print(f"Harga Tiket 2: Rp {h2}")
print(f"Harga Tiket 3: Rp {h3}")
print(f"Total Bayar: Rp {total}") 


# 3. Diskon Restoran 
harga_awal = float(input("Masukan total harga Makanan : "))
usia = int(input("Masukan Usia Pelanggan: "))

if 0 <= usia <= 12:
    diskon = 0.5 #50% diskon untuk anak-anak
elif usia >= 60:
    diskon = 0.3 #30% diskon untuk lansia
else:
    diskon = 0

harga_akhir = harga_awal * (1 - diskon)
print(f"Harga Awal: Rp {harga_awal}")


# 4. Program Beasiswa
nilai_rapor = float(input("Masukan Nilai Raport : "))
penghasilan = float(input("Masukan Penghasilan Orang Tua : "))

if nilai_rapor >= 90 and penghasilan <= 5000000:
    print("Hasil : Beasiswa Penuh")
elif nilai_rapor >= 85 and penghasilan <= 8000000:
    print("Hasil : Beasiswa 50%")
else :
    print("Hasil : Tidak Mendapat Beasiswa")


# 5. Batasan Usia Film
usia = int(input("Masukkan usia Anda: "))
kategori_film = input("Masukkan kategori film (SU/Remaja/Dewasa): ").lower()

boleh_nonton = False

if kategori_film == "su":
    boleh_nonton = True
elif kategori_film == "remaja" and usia >= 13:
    boleh_nonton = True
elif kategori_film == "dewasa" and usia >= 18:
    boleh_nonton = True

if boleh_nonton:
    print("Anda diperbolehkan menonton film ini.")
else:
    print("Maaf, usia Anda tidak mencukupi untuk kategori film ini.")


# 6. Diskon Toko
total_belanja = float(input("Masukkan total belanja: "))

if total_belanja >= 500000:
    diskon = 0.20
elif total_belanja >= 250000:
    diskon = 0.10
else:
    diskon = 0

harga_akhir = total_belanja * (1 - diskon)
print(f"Total bayar setelah diskon: Rp {harga_akhir}")


# 7. Parkir
jenis = input("Masukkan jenis kendaraan (Mobil/Motor): ").lower()
durasi = int(input("Masukkan durasi parkir (jam): "))

if jenis == "mobil":
    biaya = durasi * 5000
elif jenis == "motor":
    biaya = durasi * 2000
else:
    biaya = 0

if durasi > 5:
    biaya += 10000

print(f"Total biaya parkir: Rp {biaya}")


# 8. Transfortasi Online
jarak = float(input("Masukkan jarak perjalanan (km): "))

if jarak <= 5:
    tarif = jarak * 5000
elif jarak <= 10:
    tarif = jarak * 4000
else:
    tarif = jarak * 3000

print(f"Total tarif: Rp {tarif}")


# 9. Penerima Programmer
nilai_coding = int(input("Masukkan nilai coding (0-100): "))
nilai_interview = input("Masukkan nilai interview (A/B/C/D): ").upper()

# Cek Status Coding
if nilai_coding > 80:
    hasil_coding = "LOLOS"
elif 60 <= nilai_coding <= 80:
    hasil_coding = "DIPERTIMBANGKAN"
else:
    hasil_coding = "GAGAL"

# Cek Status Interview
if nilai_interview == "A" or nilai_interview == "B":
    hasil_interview = "LOLOS"
else:
    hasil_interview = "GAGAL"

# Keputusan Akhir
if (hasil_coding == "LOLOS" or hasil_coding == "DIPERTIMBANGKAN") and hasil_interview == "LOLOS":
    print("Selamat Kamu Berhasil Menjadi Calon Programmer")
else:
    print("Maaf Kamu Belum Berhasil Menjadi Calon Programmer")


# 10. No Punggung
nomor = int(input("Masukkan nomor punggung: "))
posisi = []

# Aturan 1 & 2 (Genap)
if nomor % 2 == 0:
    posisi.append("target attacker")
    if 50 <= nomor <= 100:
        posisi.append("berhak dipilih menjadi capten team")

# Aturan 3, 4, & 5 (Ganjil)
else:
    posisi.append("defender")
    if nomor > 90:
        posisi.append("Playmaker")
    if nomor % 3 == 0 and nomor % 5 == 0:
        posisi.append("keeper")

if posisi:
    print(f"Nomor punggung {nomor} bisa digunakan untuk posisi: {', '.join(posisi)}")
else:
    print("Nomor tidak terdaftar dalam kriteria posisi.")