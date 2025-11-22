#File I/O (Input/Output)
#Kemampuan program untuk membaca data dari menulis file dan menulis data ke file
#Dengan file I/O kita bisa:
#Menyimpan data secara permanen
#Membaca data yang sudah tersimpan
#Membuat laporan dalam bentuk file
#Memproses data dari file eksternal
#Backup dan restore data aplikasi

#Membuka dan Menutup File
#Untuk membuka file, kita bisa menggunakan function open(file, mode)
#Setelah selesai membuka file, jangan lupa tutup menggunakan function close() pada variabelnya
#Saat membuka file, kita harus tentukan modenya
#Mode File
#r = read(baca) = Membaca file yang sudah ada
#w = write(tulis) = Menulis file baru atau menimpa file lama
#a = append(tambah) = Menambah data di akhir file
#x = create(buat) = membuat file baru, error jika sudah ada

#Menulis ke File
#Untuk menulis ke file, kita bisa gunakan function write(string)
#Perlu diperhatikan, file yang sudah di close() tidak bisa ditulis lagi

print("Simpan Data Nilai")

file = open("nilai_siswa.txt", "w")

while True:
    nama = input("Nama siswa (enter untuk selesai): ")
    if nama == "":
        break

    nilai = input("Nilai: ")

    #Tulis ke file
    file.write(nama + "," + nilai + "\n")
    print("Data", nama, "berhasil disimpan!")

file.close()
print("Semua data berhasil disimpan ke nilai_siswa.txt")

#Membaca dari file
#Untuk membaca dari file, kita bisa menggunakan function read(), function ini akan mengembalikan
#seluruh isi file
#Namun mungkin kadang kita hanya ingin membaca file per-baris, maka kita bisa menggunakan
#iterasi for untuk membaca per baris

print("Menampilan Data Nilai")

file = open("nilai_siswa.txt", "r")

for line in file:
    data = line.strip().split(",")
    print(data[0], ":", data[1])

file.close()

print("Done")

#With Statement (Rekomendasi)
#Saat membaca/menulis file, kita harus berhati - hati karena jika terjadi error, dan kita lupa
#melakukan close(), maka aplikasi kita bisa terjadi Memory Leak, yaitu kondisi dimana informasi
#file masih ada di memori aplikasi, padahal kita sudah tidak menggunakan file tersebut
#Hal ini sangat berbahaya karena penggunaan memori aplikasi kita akan semakin besar tanpa kita sadari.
#with statement memastikan file otomatis tertutup, bahkan jika terjadi error
#Dengan menggunakan with statement, kita tidak perlu khawatir kita lupa menutup file dengan 
#menggunakan close()

print("Menampilkan Data Nilai")

with open("nilai_siswa.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")
        print(data[0], ":", data[1])

print("DONEE")

#Error Handling untuk File
#Walaupun selalu menutup file menggunakan with statement, tapi jika terjadi error maka tetap
#aplikasi akan terhenti
#Oleh karena itu, kita tetap perlu menggunakan try-except
#Misal, bagaimana jika file yang kita baca tidak ada, maka akan terjadi error FileNotFoundError misalnya

print("Menampilkan Data Nilai")

try:
    with open("nilai_dosen.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            print(data[0], ":", data[1])
except FileNotFoundError:
    print("File nilai_dosen.txt tidak ditemukan")
print("Hayolo dimana filenya")