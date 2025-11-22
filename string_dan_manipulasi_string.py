#String adalah tipe data untuk menyimpan teks atau kumpulan karakter.
#String ditulis dengan menggunakan tanda kutip, baik kutip tunggal (') atau kutip ganda (")
#Untuk menggabungkan string, kita bisa menggunakan tanda + (tambah)
#Tipe data string tidak dapat digabungkan dengan tipe data lain seperti integer, float atau boolean,
#karena harus dikonversikan dulu tipe data lain menjadi tipe data string
nama = "Satrya"
usia = 18
pesan = "Nama saya adalah " + nama + ", saya berusia " + str(usia) + " tahun" #wajib usia dalam string
print (pesan)
#Gunakan len() untuk mengetahui panjang string
panjang_nama = len(nama)
panjang_pesan = len(pesan)
print(panjang_nama) #6
print(panjang_pesan) #46

#Mengakses Karakter dalam String (Indexing)
#Setiap karakter dalam string memiliki posisi (index) yang dimulai dari 0 
#Untuk mengakses tiap karakter di dalam string, kita bisa gunakan kurung kotak dan
#di dalam kurung kotak tersebut disebutkan posisi indexnya
#Kita juga bisa menggunakan posisi index negatif jika ingin memulai karakter dari belakang

a = "Belajar"
print(a[0]) #B (karakter pertama dari depan)
print(a[3]) #a
print(a[6]) #r

b = "sakit"
print(b[-1]) #t (karakter pertama dari belakang) 
print(b[-3]) #k
print(b[-4]) #a

#String Slicing
#Digunakan untuk mengambil sebagian dari string
#Bisa menggunakan kurung kotak dimana di dalam kurung kotak terdapat 2 posisi index dipisahkan oleh
# : (titik dua), menunjukkan posisi awal dan akhir karakter yang ingin kita ambil
#Jika kita tidak menyebutkan posisi index awal, 
# berarti akan menggunakan default (nilai bawaan) dengan nol
#  Jika tidak menyebutkan posisi index di akhir, berarti akan menggugah default (nilai bawaan)
#dengan polisi index terakhir

nama = "Semangka"
print(nama[0:3]) #Output : Sem (karena dihitung dari indeks 0 adalah huruf pertama)
print(nama[3:]) #Output : angka (karena indeks dimulai setelah indeks 3 ke akhir)
print(nama[:3]) #Output : Sem (karena indeks dimulai dari nol hingga dibatasi indeks 3)
print(nama[:]) #Output : Semangka (karena semua indeks di print akibat tidak ada batas indeks diminta)

#String Methods (Fungsi String)
#Tipe data string memiliki method (fungsi yang menempel pada tipe data), ada banyak sekali
#method yang bisa digunakan, seperti :
#upper() untuk mengubah semua karakter string menjadi huruf besar semua
#lower() untuk mengubah semua karakter string menjadi huruf kecil semua
#title() untuk mengubah setiap awal karakter di kata menjadi huruf besar
#capitalize() untuk mengubah awal karakter menjadi huruf besar
#strip() untuk menghilangkan karakter kosong (seperti spasi) di awal dan di akhir
#replace(dari, menjadi) untuk mengganti bagian tertentu di dalam string
#count(text) untuk menghitung berapa kali text muncul
#find(next) untuk mencari posisi text muncul

nama = "Bahkars"
nama_upper = nama.upper()
print(nama_upper) #BAHKARS karena semuanya dijadikan huruf besar
nama_lower = nama.lower()
print(nama_lower) #bahkars karena semuanya dijadikan huruf kecil

nama = "jonson laba laba"
nama_title = nama.title()
print(nama_title) #Jonson Laba Laba karena setiap awal kata dibuat huruf kapital
nama_capitalize = nama.capitalize()
print(nama_capitalize) #Jonson laba laba karena hanya awal kalimat dibuat kapital

nama = "      Sayeto    "
nama_strip = nama.strip()
print(nama_strip) #Sayeto karena jarak petik dihapus oleh strip

kalimat = "Aku Jambi dan aku lupa"
kalimat_baru = kalimat.replace("lupa", "rindu")
print(kalimat_baru) #Aku Jambi dan aku rindu mengganti lupa dengan rindu

nama = "neilson"
jumlah_n = nama.count("n")
print(jumlah_n) #2 karena huruf n ada 2 dalam 1 kalimat

kalimat = "Sugeng Rawuh"
posisi = kalimat.find("Rawuh")
print(posisi) #7 karena kalimat pertama adalah indeks 0

#Escape Characters
#Escape Characters merupakan karakter - karakter khusus dalam string
#Untuk menggunakan karakter khusus kita perlu menggunakan aturan tertentu, yakni :
#\n (New Line)
#\t (Tab)
#\ (Backslash)
# " dan ' (Kutip dalam String), perlu menambahkan \ di awal

kalimat = "Persatuan Indonesia\nKeadilan Sosial"
print(kalimat) #Persatuan Indonesia (baris 1) dan Keadilan Sosial (baris 2)

data = "Nama: \t Supri\nUmur:\t 29 tahun"
print(data) #Nama Supri (baris 1) dan Umur 29 tahun (baris 2)

path = "C\\Users\\Majapahit\\Documents"
print(path) #C\Users\Majapahit\Documents

kalimat1 = "Aku mengatakan \"Mana Asalmu?\" kepadanya"
print(kalimat1) #Aku mengatakan "Mana Asalmu?" kepadanya

kalimat2 = 'I\'m not like eat pizza'
print(kalimat2) #I'm not like eat pizza

#String Interpolation
#Cara modern untuk menggabungkan variabel dengan teks
#Lebih mudah dibaca dan efisien daripada concatenation menggunakan + (plus)
#f-strings adalah cara terbaru dan direkomendasikan untuk string interpolation di Phyton
#caranya yaitu dengan menambah huruf f di awal ketika membuat string
#Selanjutnya di dalam nilai string, kita bisa menggunakan kurung kurawal {} untuk mengakses 
#variabel lain

nama = "Supri"
umur = 16
asal_kota = "Medan"

#Menggunakan f-string
profil = f"Helo, nama saya {nama}, saya berusia {umur} tahun dan saya berasal dari {asal_kota}"
print(profil) #Helo, nama saya Supri, saya berusia 16 tahun dan saya berasal dari Medan

#Lebih jelas dibandingkan dengan concatenation (tanda +)
profil_lama = "Halo, nama saya " + nama + ", saya berusia " + str(umur) + " tahun dan saya berasal dari " + asal_kota
print(profil_lama) #Helo, nama saya Supri, saya berusia 16 tahun dan saya berasal dari Medan

#f-strings dengan Expressions
#f-strings dapat mengeksekusi ekspresi langsung di dalamnya
harga = 10000
jumlah = 5
#Operasi matematika dalam f-string
total = f"Total belanja adalah Rp.{harga*jumlah}"
print(total) #Total belanja adalah Rp.50000

#Method calls dalam f-string
nama = "slamet"
salam = f"Halo {nama.upper()}!"
print(salam) #Halo SLAMET!