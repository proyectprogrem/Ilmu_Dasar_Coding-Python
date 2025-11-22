#Kontrol alur progran adalah cara untuk mengatur jalannya program berdasarkan kondisi tertentu
#Dengan kontrol alur, program bisa mengambil keputusan dan melakukan tindakan yang berbeda tergantung pada situasi

#Pernyataan If
#Pernyataan if digunakan untuk menjalankan kode hanya jika kondisi tertentu bernilai True
#Setelah if, harus ada : (titik dua)
#Kode yang akan dijalankan jika kondisi True harus diindentasi (diberi spasi di awal)

angka = int(input("Masukkan angka : "))
if angka > 0 :
    print("Angka Positif") # 12 = Angka Positif

if angka < 0 :
    print("Angka negatif") # -9 = Angka negatif

if angka == 0 :
    print("Angka nol") # 0 = Angka nol

#Pernyataan if - else
#Digunakan untuk menjalankan kode yang berbeda untuk kondisi True dan False

nilai = int(input("Masukkan nilai : "))
if nilai > 75 :
    print("Lulus") # nilai > 75 lulus
else :
    print("Tidak lulus") # nilai < 75 tidak lulus

#Pernyataan elif
#elif (else if) digunakan untuk mengecek beberapa kondisi secara berurutan

nilai = int(input("Masukkan nilai : "))
if nilai >= 90:
    print("A")
elif nilai >= 80:
    print("B")
elif nilai >= 70:
    print("C")
else:
    print("D")

#Kondisi dengan Operator Logika
#Karena kondisi harus bernilai boolean, artinya kita bisa menggunakan operator, misal operator logika seperti and, or, dan not

umur = int(input("Masukkan umur : "))
punya_sim = input("Punya SIM? (ya/tidak) : ")

if umur >= 17 and punya_sim == "ya":
    print("Boleh mengendarai mobil")
else:
    print("Tidak boleh mengendarai mobil")

#Nested if (if bersarang)
#Bisa menempatkan if di dalam if yang lain

username = input("Username: ")
password = input("Password: ")

if username == "admin":
    if password == "9876":
        print("Login berhasil")
        print("Selamat datang Admin")
    else:
        print("Password salah")
else:
    print("Username tidak ditemukan")

#Pernyataan Match Case
#Fitur alternatif yang lebih bersih untuk elif yang banyak

hari = input("Masukkan nama hari: ").lower()

match hari:
    case "senin" | "selasa" | "rabu" | "kamis" | "jumat":
        print("Kerja kerja")
    case "sabtu" | "minggu":
        print("libur oii")
    case _:
        print("hari apaan tuhh")

#Conditional Expression (Ternary Operator)
#Memungkinkan kita menulis kondisi sederhana dalam satu baris

angka = int(input("Masukkan angka : "))
#Dengan if-else biasa
if angka >= 0:
    print("Bilangan asli")
else:
    print("Bilangan tidak asli")
#Dengan ternary operator (lebih singkat)
hasil = "Bilangan Asli" if angka >= 0 else "Bilangan tidak asli"
print("Angka tersebut adalah", hasil)