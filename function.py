#Function
#Blok kode yang dapat digunakan berulang kali
#Membantu kita menulis kode lebih terorganisir, mudah dibaca, dan mudah dipelihara
#Dengan function, kita tidak perlu menulis kode yang sama berkali - kali

#Membuat function
#Function dibuat dengan kata kunci def
#Lalu diikuti dengan nama function dan diakhiri dengan kurung buka dan tutup
#Biasanya function dibuat seperti nama variable, snake_case, dan huruf kecil semua
#Isi function harus terdapat spasi untuk menandakan bahwa itu adalah isi dari functionnya
#Untuk memanggil function, kita bisa langsung panggil dengan nama_function lalu diikuti dengan kurung buka tutup

def nama_function():
    #kode yang akan dijalankan
    print("Halo dari function")
#Memanggil function
nama_function() #Halo dari function
nama_function() #Halo dari function
nama_function() #Halo dari function

#Function dengan parameter
#Parameter memungkinkan kita mengirim data ke function
#Caranya kita bisa menambahkan nama parameter diantara kurung buka dan kurung tutup di function
#Jika ingin menambah lebih dari satu parameter, kita bisa menggunakan karakter koma sebagai pemisah parameter tersebut
#Saat memanggil function, kita wajib mengisi data pada parameter functionnya

def sapa_nama(nama): #(nama) adalah parameter
    print("Halo", nama)
    print("Senang bisa ketemu")
#Memanggil function dengan argument
sapa_nama("Bobby") #Halo Bobby. Senang ...
sapa_nama("Susti")  #Halo Susti. Senang ...

def hitung_luas_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    print("Luas persegi panjang adalah", luas, "cm")

hitung_luas_persegi_panjang(10, 5) #Luas persegi panjang adalah 50 cm
hitung_luas_persegi_panjang(11, 2) #Luas persegi panjang adalah 22 cm

#Function dengan return value
#Saat membuat function, mungkin kita ingin function tersebut melakukan suatu kegiatan
# dan hasil kegiatan tersebut ingin kita dapatkan
#Function bisa mengembalikan nilai dari kegiatan yang dilakukan di dalam function
# Function bisa mengembalikan nilai menggunakan kata kunci return
# Setelah kata kunci return, diikuti dengan nilai yang akan dikembalikan di function tersebut

def hitung_luas_lingkaran(radius):
    pi = 3.14159
    luas = pi * radius * radius
    return luas
luas1 = hitung_luas_lingkaran(5)
luas2 = hitung_luas_lingkaran(10)
#wajib ada return agar hasil tidak none dan totalnya tidak error
print("Luas lingkaran radius 5:", luas1) #Luas lingkaran radius 5: 78.53975
print("Luas lingkaran radius 10:", luas2) #Luas lingkaran radius 10: 314.159
print("Total luas : ", luas1 + luas2) #Total luas :  392.69875

#Default parameter
#Saat menambahkan parameter di function, kita wajib mengisi nilai para parameter tersebut ketika
# memanggil functionnya
#Kita juga bisa menambahkan default parameter, yaitu nilai awal untuk parameter tersebut
#Hal ini menjadikan jika kita tidak mengisi nilai pada parameter tersebut, maka parameter tersebut
# akan menggunakan parameter awal
#Posisi default parameter, tidak boleh di depan parameter biasa, harus di belakang parameter biasa
# Untuk membuat default parameter, cukup tambahkan = (sama dengan) lalu diikuti denga nilai awalnya

def sapa(nama, sapaan="Hello"): #sapaan="Hello" adalah default parameter
    print(sapaan, nama)
sapa("Said") #Hello Said
sapa("Ruweh", "Hii") #Hii Ruweh
sapa("Dikson", "Haloha") #Haloha Dikson

#Keyword Argument
#Argument adalah nilai yang kita kirim ke parameter function ketika kita memanggil function
#Saat memanggil function, posisi argument harus sama dengan posisi parameter di function
#Namun, jika kita ingin mengubah posisi argument, sehingga posisinya tidak harus sama
#dengan posisi parameter, maka kita harus menyebutkan nama parameternya saat memanggil function
# Fitur ini disebut Keyword Argument
#Saat menggunakan Keyword Argument, kita juga bisa mengkombinasikan dengan argument biasa

def perkenalan(nama, umur, kota):
    print("Nama:", nama)
    print("Umur:", umur, "tahun")
    print("Asal:", kota)
    print("---")
#Positional arguments (urutan harus sesuai)
perkenalan("Sadio", 18, "Majalengka") #Nama: Sadio, ....
#Keyword arguments (urutan bebas) (walaupun acak tetapi urutannya tetap sama dengan positional arguments)
perkenalan(kota = "Palangkaraya", nama = "Siod", umur = 19) #Nama: Siod, ....
perkenalan(umur = 28, kota = "Jakarta", nama = "Sudewo") #Nama: Sudewo, ....

def buat_profil(nama, umur, kota = "Jateng", pekerjaan = "Pengangguran"):
    print(f"=== PROFIL {nama.upper()} ===")
    print(f"Umur: {umur} tahun")
    print(f"Kota: {kota}")
    print(f"Pekerjaan: {pekerjaan}")
    print() #print baris kosong
#Positional + keyword arguments
buat_profil("Sabcer", 26) #Menggunakan default (=== PROFIL SABCER ===)
buat_profil("Sion", 10, kota = "Jakbar") #=== PROFIL SION ===
buat_profil("Cion", 19, pekerjaan = "Polisi")
buat_profil("Angel", 18, kota = "Jambi", pekerjaan = "Mahasiswi")

#Local Variable
#Saat kita membuat variabel di dalam function, maka variabel tersebut bersifat local di function itu,
#artinya tidak bisa digunakan di luar function
def fungsi_test():
    x = 16
    print("Nilai x di dalam fungsi:", x)
fungsi_test()
#print(x) #Error, karena x tidak dapat diakses di luar fungsi

#Global Variable
#Variable yang kita buat di luar function, maka bisa digunakan di dalam function, atau bersifat global
#Namun, kita tidak bisa mengubah nilai dari global variable di dalam function, jika kita ingin
#mengubah nilai dari global variable, maka kita harus gunakan kata kunci global di dalam functionnya
nama_global = "Sudiwo" #Global variable
def tampilkan_nama():
    print("Nama:", nama_global) #Bisa mengakses global variable
def ubah_nama():
    global nama_global
    nama_global = "Bromo" #Mengubah global variable

tampilkan_nama() #Nama: Sudiwo
ubah_nama()
tampilkan_nama() #Nama: Bromo

#Parameter dinamis
#Phyton mendukung parameter dinamis
#Kita bisa menambahkan tanda * sebelum nama parameter untuk memberi tahu
#bahwa itu adalah parameter dinamis berupa List
#Atau kita bisa gunakan tanda ** sebelum nama parameter untuk memberi tahu bahwa itu adalah parameter 
#berupa Dictionary

def cetak_list(*list):
    for item in list:
        print(item)
cetak_list(1, 2, 3, 4, 5) #1, 2 ke bawah, dst

def cetak_dict(**dict):
    for key, value in dict.items():
        print(f"{key}: {value}")
cetak_dict(nama = "Seubek", umur = 13, asal = "Medan") #nama = Seubek, umur ke bawah, dst
