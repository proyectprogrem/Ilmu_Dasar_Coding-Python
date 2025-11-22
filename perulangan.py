#Perulangan (loop) adalah cara untuk menjalankan kode yang sama berulang kali
#Dengan perulangan, kita bisa menghemat waktu dan membuat kode lebih efisien daripada menulis kode yang sama berkali - kali

#For Loop
#Digunakan untuk mengulang kode sejumlah tertentu dan mengiterasi melalui sekumpulan data
#Biasanya menggunakan function range() untuk membuat urutan angka untuk perulangannya

#Mencetak angka 0 sampai 4 
for i in range(5):
    print(i)

#Mencetak angka 1 sampai 5
for i in range (1, 6):
    print(i)

#Mencetak "Hello" sebanyak 3 kali
for i in range(3):
    print("Hello")

#Menghitung mundur
print("Menghitung mundur : ")
for i in range(5, 0, -1):
    print("Mulai dari - ", i)

#For loop juga bisa mengiterasi setiap karakter dalam string
nama = "Supri"
for huruf in nama:
    print(huruf)

kata = input("Masukkan kata : ")
print("Huruf -huruf dalam kata: ")
for karakter in kata:
    print("-", karakter)

#While loop
#Mengulang kode selama kondisi tertentu masih True

#Mencetak angka 1 sampai 5
angka = 1
while angka <= 5:
    print(angka)
    angka += 1
#Input sampai benar
password = ""
while password != "1234":
    password = input("Masukkan password : ")
    if password != "1234":
        print("Password salah")
print("Password benar")

#Break and Continue
#Break digunakan untuk keluar dari perulangan
#Continue digunakan untuk melanjutkan ke iterasi berikutnya

#Game tebak angka dengan break
angka_rahasia = 19

while True:
    tebakan = int(input("Tebak angka 10 - 20 : "))

    if tebakan == angka_rahasia:
        print("Selamat")
        break
    else:
        print("Salah, coba lagi")

#Mencetak angka ganjil saja
for i in range(10):
    if i % 2 == 0: #jika genap
        continue #lewati, lanjut ke angka berikutnya
    print(i) #hanya mencetak angka ganjil

#loop dengan else
#fitur unik phyton dimana loop bisa memiliki clause else yang dieksekusi jika loop selesai secara
#normal (tidak dengan break)

#Mencari huruf dalam kata
kata = input("Masukkan kata: ")
huruf_dicari = input("Masukkan huruf yang dicari: ")

for huruf in kata:
    if huruf == huruf_dicari:
        print("Huruf", huruf_dicari, "ditemukan dalam kata!")
        break
else:
    print("Huruf", huruf_dicari, "tidak ditemukan di dalam kata.")

#Mencari password yang benar dengan batas percobaan
password_benar = "Ayam1234"
percobaan = 0
max_percobaan = 3

while percobaan < max_percobaan:
    password = input("Masukkan password : ")
    percobaan += 1

    if password == password_benar:
        print("login berhasil bang")
        break
    else:
        print("Password ente salah. Sisa nyoba:", max_percobaan - percobaan)
else:
    print("Ente udah banyak nyobain. Akses diblokir")

#Perulangan bersarang (nested loop)
#Kita bisa menempatkan perulangan di dalam perulangan

#Tabel perkalian lengkap
print("Tabel Perkalian 1 - 5:")
for i in range (1,  6):
    for j in range(1,  6):
        hasil = i * j
        print(i, "x", j, "=", hasil)
    print("---")