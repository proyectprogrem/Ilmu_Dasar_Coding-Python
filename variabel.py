nama = "Adi" # kotak 'nama' berisi text dari "Adi"
x = 17 # kotak 'x' berisi angka yakni 17
y = 123.4 # kotak 'y' berisi desimal yakni 123.4

# Aturan Penamaan Variabel :
#Tidak boleh dimulai dengan angka
#Tidak boleh pakai tanda minus
#Tidak boleh pakai keyword Phyton
#Tidak boleh ada spasi

#Tipe Data Dasar Phyton :
#Integer (int) - bilangan bulat
#Bilangan bulat postif dan negatif :
umur = 17
kerugian = -1000
nol = 0
#Bilangan Phyton menghandle angka besar :
populasi_semut = 223212123322342
print(type(kerugian)) #<class 'int'>
print(type(populasi_semut)) #<class 'int'>

#Float - bilangan desimal
#Bilangan desimal
harga_diskon = 12.500
kesalahan = -1.5
#Notasi scientific
speed_of_light = 3e8 #300000000.0
very_small = 10e-7 #1e-06
print(type(harga_diskon)) #<class 'float'>
print(type(kesalahan)) #<class 'float'>
print(type(speed_of_light)) #<class 'float'>
print(type(very_small)) #<class 'float'>

#String (str) - teks
#String dengan single quotes
nama_saya = 'Budiono'
Alamat_saya = 'Pemalang'
#String dengan double quotes
pesan = "Selamat datang para pembelajar"
#String dengan triple quotes (multi-line)
puisi = """
Ini adalah pembelajaran
Yang begitu berharga
dari sang Pembelajar
"""
#String kosong
empty_string = ""
another_empty = ''
print(pesan) #Selamat datang para pembelajar
print(puisi) #Ini adalah pembelajaran. Yang begitu berharga. dari sang Pembelajar
print(empty_string) #<class 'str'>
print(type(nama_saya)) #<class 'str'>
print(type(Alamat_saya)) #<class 'str'>

#Boolean (bool) - True/False
is_student = True
print(1 > 2) #False
print(type(is_student)) #<class 'bool'>

#Assigment dasar
nama = "Ardi"
umur = 15
tinggi = 155.5
is_working = False

#Multiple assigment
x = y = z = 0
a, b, c = 1, 2, 3
nama, usia = "Satrio", 19
print(nama) #Satrio
print(a, b, c) #1 2 3

#Mengubah nilai variabel
skor = 80
print(skor) #80
skor = 95 #Mengubah nilai
print(skor) #95
if skor == 95: #Pembuktian
    print("Tidak lulus")

#Menggunakan variabel dalam operasi
nama_depan = "Budi"
nama_belakang = "Kusir"
nama_lengkap = nama_depan + " " + nama_belakang

panjang = 10
lebar = 10
luas = panjang * lebar
#Menggunakan variabel dalam print
print("Nama lengkap:", nama_lengkap) #Nama lengkap: Budi Kusir
print("Luas persegi panjang adalah", luas, 'cm') #Luas persegi panjang adalah 100 cm

#Menginput variabel
umur_teks = input("Masukkan umur anda: ") #Contoh = 10
print("Umur Anda:", umur_teks) #Umur Anda: 10
print("Tipe data:", type(umur_teks)) #Tipe data: <class 'str'>

#Konversi Tipe Data
#Konversi tipe data adalah mengubah data dari satu tipe ke tipe lainnya
#int() mengubah string atau data lain menjadi integer (bilangan bulat)
#str() mengubah integer atau data lain menjadi string (teks)
#float() mengubah string atau integer menjadi float (bilangan desimal)
#bool() mengubah data lain menjadi boolean (True/False)