def app_penjumlahan():
    angka1 = int(input("Angka 1: "))
    angka2 = int(input("Angka 2: "))
    hasil = angka1 + angka2
    print("Hasil penjumlahan", hasil)
    print("Selesai")
    input ("Enter untuk lanjut")

def app_pengurangan():
    angka1 = int(input("Angka 1: "))
    angka2 = int(input("Angka 2: "))
    hasil = angka1 - angka2
    print("Hasil pengurangan", hasil)
    print("Selesai")
    input ("Enter untuk lanjut")

def app_perkalian():
    angka1 = int(input("Angka 1: "))
    angka2 = int(input("Angka 2: "))
    hasil = angka1 * angka2
    print("Hasil perkalian", hasil)
    print("Selesai")
    input ("Enter untuk lanjut")

def app_pembagian():
    angka1 = int(input("Angka 1: "))
    angka2 = int(input("Angka 2: "))
    hasil = angka1 / angka2
    print("Hasil pembagian", hasil)
    print("Selesai")
    input ("Enter untuk lanjut")

def app_menu():
    while True:
        print("Program Kalkulator Sederhana")
        print("1.Penjumlahan")
        print("2.Pengurangan")  
        print("3.Perkalian")  
        print("4.Pembagian")
        print("5.Keluar")
        print("Program Kalkulator Sederhana")

        pilihan = int(input("Pilihan: "))

        if pilihan == 1:
            app_penjumlahan()
        elif pilihan == 2:
            app_pengurangan()
        elif pilihan == 3:
            app_perkalian()
        elif pilihan == 4:
             app_pembagian()
        elif pilihan == 5:
            print("Byee")
            break
app_menu()

