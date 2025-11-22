#Error
#Error adalah kesalahan yang terjadi saat program berjalan
#Ketika error terjadi, program akan berhenti dan menampilkan pesan error

#SyntaxError
#Kesalahan sintaks
#Contoh : print("hello world"

#NameError
#Variabel tidak ditemukan
#Contoh : print(nama) karena variabel 'nama' belum didefinisikan

#TypeError
#Kesalahan tipe data
#Contoh : print("5" + 5) karena tidak bisa menambah string dengan angka

#ValueError
#Nilai tidak valid
#Contoh : angka = int("abc") karena tidak bisa convert "abc" ke integer

#IndexError
#Index tidak valid/tidak ditemukan
#Contoh : 
#list_data = [1, 2, 3]
#print(list_data[5]) error karena index 5 tidak ada

#KeyError
#Key tidak valid/tidak ditemukan
#Contoh :
#data = {"nama": "Joby"}
#print(data["umur"]) error karena key umur tidak ada

#ZeroDivisionError
#Pembagian dengan nol karena komputer tidak mengenali angka tak terhingga
#Contoh : print(10/0) Error karena tidak bisa dibagi nol

#Penanganan Error
#Penanganan error memungkinkan program untuk menangani error dengan baik tanpa berhenti secara tiba - tiba

#Try-Except
#Digunakan untuk menangani error yang mungkin terjadi
#Contoh :
print("Kalkulator Sederhana")
try:
    angka1 = int(input("Angka 1 : "))
    angka2 = int(input("Angka 2: "))
    hasil = angka1/angka2
    print("Hasil:", hasil)
except:
    print("Terjadi error dalam perhitungan")

#Menangani error spesifik
#Saat menangani error, mungkin kita ingin melakukan hal yang berbeda untuk jenis error yang berbeda
#Kita bisa menyebutkan tipe errornya setelah kata kunci except, sehingga jika terjadi
#error jenis tersebut, maka bagian except tersebut yang akan diekseskusi
#Kita bisa menambahkan lebih dari satu except
#Contoh
try:
    a = int(input("Masukkan angka pertama : "))
    b = int(input("Masukkan angka kedua : "))
    hasil = a/b
    print("Hasil pembagian:", hasil)
except ValueError:
    print("Masukkan angka yang valid")
except ZeroDivisionError:
    print("Tidak bisa dibagi dengan nol")
except:
    print("Terjadi kesalahan")

#Try-Except-Else
#try-except juga memiliki bagian else seperti pada if dan for
#Bagian else dijalankan jika tidak ada error pada try-except
#Jika terjadi error, bagian else tidak akan dijalankan
#Contoh :
try:
    angka = int(input("Masukkan angka : "))
except ValueError:
    print("Input tidak valid")
else:
    print("Angka yang anda masukkan:", angka)
    if angka > 0:
        print("Angka +")
    elif angka < 0:
        print("Angka -")
    else:
        print("Angka 0")

#Try Except Finally
#Else di try-except hanya dijalankan ketika tidak ada error
#Bagaimana jika kita ingin melakukan sesuatu, baik itu jika terjadi error ataupun tidak?
#Kita bisa menggunakan finally
#finally selalu dijalankan, baik ada error atau tidak
#Contoh:
try:
    angka = int(input("Masukkan angka : "))
    print("Angka anda:", angka)
except ValueError:
    print("Input tidak valid")
finally:
    print("Selesai juga coyy")