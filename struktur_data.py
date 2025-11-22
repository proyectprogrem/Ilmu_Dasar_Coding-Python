#Struktur data atau data structures adalah cara untuk menyimpan dan mengorganisir data dalam program
#Pada kali ini akan belajar menyimpan banyak nilai sekaligus dalam 1 variabel

#List(Daftar)
#Kumpulan data yang bisa menyimpan banyak nilai dalam satu variabel
#Ditulis dengan menggunakan kurung siku []

#list kosong
daftar_kosong = []
print(daftar_kosong)
#list dengan angka
angka = [1,2,3,4,5]
print(angka) #[1, 2, 3, 4, 5]

#list dengan string
nama = ["ais","dem","dah"]
print(nama) #['ais', 'dem', 'dah']
#List campuran
campuran = ["Aila", 18, "tahun dengan si selama", 2, "tahun"]
print(campuran) #['Aila', 18, 'tahun dengan si selama', 2, 'tahun']

#Manipulasi List
#Mengakses list, sama seperti string, list menggunakan index yang dimulai dari 0
#Mengubah elemen list, bisa menggunakan index dan ubah seperti mengubah variabel
#Menambah elemen ke list, bisa menggunakan method append(data) untuk menambah di akhir
#dan insert(index, data) untuk menambah setelah index
#Menghapus elemen dari list, bisa menggunakan method remove(index)
#atau method pop() untuk menghapus elemen terakhir.
#Untuk menghitung panjang list, bisa menggunakan function len()
#List juga bisa digabungkan dengan list lain menggunakan operator + (tambah)
#List juga sama dengan string, bisa di iterasi menggunakan for loop

#Mengakses elemen
buah = ["Jeruk", "Apel", "Semangka", "Durian", "Alpukat"]
print(buah[0]) #Jeruk
print(buah[1]) #Apel
print(buah[4]) #Alpukat

#Mengubah elemen
warna = ["Merah", "Hijau", "Biru"]
print(warna) #['Merah', 'Hijau', 'Biru']
warna[1] = "Ungu"
print(warna) #['Merah', 'Ungu', 'Biru']

#Menambah elemen
sayur = ["Bayam", "Kangkung"]
sayur.append("Sawi")
print(sayur) #['Bayam', 'Kangkung', 'Sawi']

buah = ["Nangka", "Mangga"]
buah.insert(0, "Salak")
print(buah) #['Salak', 'Nangka', 'Mangga']

#Menghapus elemen
buah = ["Nangka", "Mangga", "Salak"]
buah.remove("Nangka")
print(buah) #['Mangga', 'Salak']

buah = ["Nangka", "Mangga", "Salak"]
buah.pop()
print(buah) #['Nangka', 'Mangga']

buah = ["Nangka", "Mangga", "Salak"]
del buah[1]
print(buah) #['Nangka', 'Salak']

#Mengecek panjang elemen
warna = ["Merah", "Hijau", "Biru"]
print(len(warna)) #3

#Menggabungkan elemen
satu = [1,2,3,4,5]
print(satu) #[1, 2, 3, 4, 5]
dua = [6,7,8,9,10]
print(dua) #[6, 7, 8, 9, 10]

gabungan = satu + dua
print(gabungan) #[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#Iterasi for loop elemen
banyak_sayur = ["Sawi", "Kangkung", "Bayam", "Kol", "Paprika"]
for sayur in banyak_sayur:
    print(sayur) #Sawi di atas Kangkung dan di atas lainnya
#Atau
for i in range(0, len(banyak_sayur)):
    print(banyak_sayur[i]) #Sawi di atas Kangkung dan di atas lainnya

if "Sawi" in banyak_sayur:
    print("Ada sawi cuyy") #Ada sawi cuyy
else:
    print("Beli sawi sono")

#Tuple
#Mirip dengan list tetapi tidak bisa diubah setelah dibuat
#Tuple ditulis dengan kurung biasa()
#Untuk membuat tuple, kita bisa langsung menggunakan kurung, misal (satu, dua, tiga)
#Kita bisa buat data bebas berapapun yang diinginkan
#Untuk mengakses data di tuple, sama seperti string dan list, kita bisa menggunakan kurung kotak
#Tuple tidak bisa diubah setelah dibuat, jadi tidak ada operasi untuk mengganti atau menghapus data di tuple
#Untuk mengetahui panjang tuple, kita bisa gunakan function len(tuple)
#Sama seperti list, kita juga bisa melakukan iterasi di tuple

point = ( 2, 3, 5)
print(point[0]) #2
print(point[2]) #5

#Untuk data yang tidak berubah
tanggal_lahir = (16, 9, 1999) #tanggal, bulan, tahun
print("Tanggal lahir anda adalah:", tanggal_lahir) #Tanggal lahir anda adalah: (16, 9, 1999)

#iterasi di tuple
for e in tanggal_lahir:
    print(e) #16 di atas 9 di atas 1999

#iterasi di tuple dengan index
for i in range(len(tanggal_lahir)):
    print(tanggal_lahir[i]) #16 di atas 9 di atas 1999

#Dictionary (kamus)
#Menyimpan data dalam pasangan key-value (kunci-nilai).
#Ditulis dengan kurung kurawal {}
#Untuk membuat dictionary, kita perlu menentukan key dan valuenya
#Key di dictionary bisa tipe data seperti string, integer, float, boolean, namun kebanyakan orang menggunakan string sebagai key nya
#Untuk mengakses dan mengubah value di dictionary, kita bisa gunakan key dengan kurung kotak, seperti di list
#Untuk menghapus value di dictionary, kita bisa gunakan kata kunci del
#Untuk mengetahui panjang dictionary, kita bisa menggunakan len(dictionary)
#Dictionary juga bisa di iterasi menggunakan perulangan for sama seperti mengembalikan key nya

#Dictionary dengan data
siswa = {
    "nama" : "Supri",
    "umur" : 12,
    "kelas" : "9B"
}
print(siswa) #{'nama': 'Supri', 'umur': 12, 'kelas': '9B'}

print(siswa["nama"]) #Supri
print(siswa["umur"]) #12
print(siswa["kelas"]) #9B

#Menubah nilai
siswa["umur"] = 15
print(siswa) #{'nama': 'Supri', 'umur': 15, 'kelas': '9B'}

#Mengubah key - value
del siswa["kelas"]
print(siswa) #{'nama': 'Supri', 'umur': 15}

#Mengiterasi keys
for key in siswa:
    print(key, ":", siswa[key]) #nama : Supri diatas umur : 15 dst

#Mengiterasi key - value pairs
for key, value in siswa.items():
    print(key, "=", value) ##nama : Supri diatas umur : 15 dst

#Set(Himpunan)
#Adalah kumpulan data yang tidak berurutan dan tidak memiliki elemen duplikat
#Ditulis dengan kurung kurawal {} atau fungsi set ()
#Untuk menambahkan data ke set, kita bisa menggunakan method add(value)
#Untuk menghapus data di set, kita bisa menggunakan method remove(value)
#Karena data di set tidak duplicate dan tidak berurutan, maka tidak bisa diakses menggunakan index
#Untuk mengakses data di set, biasanya menggunakan perulangan for

warna = {"Merah", "Hitam", "Hijau"}
#Menambah elemen
warna.add("Ungu")
warna.add("Oranye")
print(warna) #{'Oranye', 'Hijau', 'Ungu', 'Merah', 'Hitam'}

#Menghapus elemen
warna.remove("Merah")
print(warna) #{'Oranye', 'Hijau', 'Ungu', 'Hitam'}

#Menampilkan elemen
for a in warna:
    print(a) #Oranye di atas hijau, dst