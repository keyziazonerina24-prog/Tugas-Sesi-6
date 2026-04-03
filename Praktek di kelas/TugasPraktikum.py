tugas = int(input("Masukkan nilai tugas: "))
uts = int(input("Masukkan nilai UTS: "))
uas = int(input("Masukkan nilai UAS: "))

nilai_akhir = (tugas * 0.3) + (uts *0.3) + (uas * 0.4)

print("Nilai Akhir : ",nilai_akhir)
print("\n")

#operator penugasan 
nilai_tugas = 0
nilai_uts = 0
nilai_uas = 0

nilai_tugas += 20
nilai_uts += 20
nilai_uas += 20

print("=========================")
print("Nilai Tugas : ",nilai_tugas)
print("Nilai UTS : ",nilai_uts)
print("Nilai UAS : ",nilai_uas)

#oprator perbandingan 
nilai_akhir = (int(nilai_tugas) * 0.3) + (int(nilai_uts) *0.3) + (int(nilai_uas) * 0.4)
print("Nilai Akhir : ",nilai_akhir)

#oprator Logika
if (int(nilai_akhir) >= 70) and (int(nilai_uts) >= 70):
    print("Lulus")
elif nilai_akhir <= 70:
    print("Remedial")
elif nilai_akhir <= 50:
    print("Tidak Lulus")

#oprator identitas
nilai_asli = [nilai_tugas,nilai_uts,nilai_uas]
nilai_backup = nilai_asli

nilai_backup is nilai_asli
cek_nilai = nilai_asli

cek_nilai = nilai_backup == nilai_asli
print("Nilai asli : ",nilai_asli)
print("Nilai backup : ",nilai_backup)

if cek_nilai:
    print("mengacu pada objek yang sama")
else:
    print("tidak mengacu pada objek yang sama")

#oprator keanggotaan
anggota = ["indah","Budi","Citra","Dewi"] 
print("Apakah Juan terdaftar sebagai anggota?")
print("Hasil:", "Juan" in anggota)

#oprator bitwise
a = 6
b = 3

print("hasil AND:", a&b, "adalah",bin(a&b))
print("hasil OR:", a|b, "adalah",bin(a|b))
print("hasil XOR:", a^b, "adalah",bin(a&b))
print("hasil SHIFT KANAN:", a<<b, "adalah",bin(a<<b))
print("hasil SHIFT KANAN:", a>>b, "adalah",bin(a>>b))
