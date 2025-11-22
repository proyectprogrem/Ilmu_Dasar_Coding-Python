def app_tebak_angka():      # Fungsi ini didefinisikan dulu
    import random
    angka_acak = random.randint(1, 10)
    maksimal_tebakan = 3
    tebakan = 0
    while tebakan < maksimal_tebakan:
        tebakan += 1
        angka_user = int(input("Masukkan angka: "))
        if angka_user > angka_acak:
            print("Terlalu besar")
        elif angka_user < angka_acak:
            print("Terlalu kecil")
        else:
            print("Selamat, Anda benar")
            break
    else:
        print("Kamu telah melewati batas percobaan")
        print(f"Angka acaknya adalah {angka_acak}")

def app_menu():             # Fungsi menu didefinisikan setelahnya
    while True:
        print("Tebak Angka Sederhana")
        print("1. Tebak Angka")
        print("2. Keluar")
        pilihan = int(input("Pilihan: "))

        if pilihan == 1:
            app_tebak_angka()   # baru bisa dipanggil
        elif pilihan == 2:
            print("Program Selesai")
            break
        else:
            print("Pilih yang logis sedikit")

app_menu()   # ← dipanggil paling bawah
