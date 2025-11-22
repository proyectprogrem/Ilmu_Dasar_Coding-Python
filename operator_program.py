#Operator adalah simbol yang digunakan untuk melakukan operasi pada variabel dan nilai. 
#Phyton memiliki beberapa jenis operator yang bisa kita gunakan untuk memanipulasi data.

#Operator Aritmatika
#Operator aritmatika digunakan untuk melakukan operasi matematika
#Terdapat beberapa jenis operator aritmatika
#Operator dasar seperti + (tambah), - (kurang), / (bagi)
#Operator pembagian bulat dan modulo, seperti // (pembagian bulat), % (modulo, sisa pembagian)
#Operator pangkat, seperti ** (pangkat)

a = 15
b = 3

print(a + b) #18
print(a - b) #12
print(a * b) #45
print(a / b) #5.0

print(a // b) #5
print(a % b) #0 karena tidak bersisa

#Contoh praktis modulo
print(10 % 2) #0 karena tidak bersisa
print(11 % 2) #1 karena pembagian berisa 1

a = 3
b = 2
print(a ** b) #9 3 pangkat 2
print(2 ** 2) #4 2 pangkat 2

#Operator Assignment (Penugasan)
#Digunakan untuk memberikan nilai pada variabel menggunakan tanda = (sama dengan)
#Compound Assigment, yaitu operator yang menggabungkan operasi aritmatika dengan assigment

x = 13
print("x awal: ", x) #x awal:  13

x += 10 # sama dengan: x = x + 10
print("x setelah += 5 : ", x) #x setelah += 5 :  23

x -= 8 # sama dengan: x = x - 8
print("x setelah -= 8 : ", x) #x setelah -= 8 :  15

x *= 5 #sama dengan: x = x *5
print("x setelah *= 5 : ", x) #x setelah *= 5 :  75

x /= 4 #sama dengan: x = x / 4
print("x setelah /= 4 : ", x) #x setelah /= 4 :  18.75

#Operator Perbandingan
#Digunakan untuk membandingkan 2 nilai dengan hasil True atau False

a = 20
b = 10
c = 20
print(a > b) #True (20 lebih besar dari 10)
print(c < b) #False (10 lebih besar dari 20)
print(a >= c) #True (20 lebih besar sama dengan 20)
print(a <= b) #False (10 lebih kecil sama dengan 10)
print(a == b) #False (20 sama dengan 10)
print(a != b) #True (20 tidak sama dengan 10)

#Operator logika
#Digunakan untuk menggabungkan atau memodifikasi nilai boolean
#and (dan), menghasilkan True jika kedua kondisi True
#or (atau), menghasilkan True jika salah satu kondisi True
#not (tidak), membalik nilai boolean

umur = 30
print(umur > 15 and umur < 40) #True

hari = "Senin"
print(hari == "Minggu" or hari == "Senin") #True

aktif = True
print(not aktif) #False

#Operator string
#Operator khusus untuk bekerja dengan string
#Concatenation (+), menambah string
#Repetition (*), mengulang string sejumlah angka
#Membership (in), mengecek apakah text ada dalam string

nama_depan = "Joko"
nama_belakang = "Susio"
nama_lengkap = nama_depan + " " + nama_belakang
print(nama_lengkap) #Joko Susio kumpulan string

kata = "Sea"
print(kata * 3) #SeaSeaSea kata dikali 3

garis = "-"
print(garis * 5) #----- garis dikali 5

kalimat = "Belajar itu seronok"
print("seronok" in kalimat) #True ada kata seronok dalam kalimat
print("sangat" in kalimat) #False tidak ada kata sangat dalam kalimat

#Prioritas operator
#Operator memiliki urutan prioritas (precedence)
#Operator dengan prioritas lebih tinggi akan diekseskusi terlebih dahulu
#Urutan prioritas (dari tinggi ke rendah):
# ** (pangkat)
# *, /, //, % (kali, bagi)
# +, - (tambah, kurang)
# ==, !=, <, >, <=, >= (perbandingan)
# not (logika not)
# and (logika and)
# or (logika or)