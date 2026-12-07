from colorama import Fore, init

init(autoreset=True)
riwayat = []

while True:
    print(Fore.LIGHTCYAN_EX + "\n=== SELAMAT DATANG DI TOKO ES KRIM ===")
    print("1. Lihat Menu")
    print("2. Transaksi Baru")
    print("3. Lihat Riwayat")
    print("4. Keluar")

    pilihan = input("\nMasukkan angka 1-4: ")

    if pilihan == "1":
        print(Fore.YELLOW + "\n--- DAFTAR MENU ---")
        print("1. Es Krim Cokelat  - Rp20.000")
        print("2. Es Krim Vanila   - Rp20.000")
        print("3. Es Krim Stroberi - Rp20.000")

    elif pilihan == "2":
        print(Fore.GREEN + "\n--- TRANSAKSI BARU ---")
        pesanan = input("Masukkan Nama Es Krim yang Dipesan: ")
        jumlah = int(input("Masukkan Jumlah Pesanan: "))
        riwayat.append(f"{pesanan} (x{jumlah})")
        print(Fore.GREEN + "Pesanan berhasil dicatat!")

    elif pilihan == "3":
        print(Fore.MAGENTA + "\n--- RIWAYAT TRANSAKSI ---")
        if len(riwayat) == 0:
            print("Belum ada riwayat transaksi.")
        else:
            for item in riwayat:
                print("-", item)

    elif pilihan == "4":
        print(Fore.LIGHTCYAN_EX + "\nTerima kasih sudah berkunjung!")
        break

    else:
        print(Fore.RED + "\nPilihan tidak valid! Silakan masukkan angka 1-4.")
