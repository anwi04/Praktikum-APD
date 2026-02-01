from login import login
from data_laundry import tampilkan_data, tambah_data, ubah_data, hapus_data
from diskon import menu_diskon

login()

while True:
    contoh_data = ("Rafi", "Sneakers", "Deep Clean", 50000, "Selesai")
    print("Contoh data :", contoh_data)
    print("------------------------------------------------------------------")
    print("===== MENU UTAMA =====")
    print("1. Tambah Data Laundry")
    print("2. Lihat Semua Data")
    print("3. Ubah Status Laundry")
    print("4. Hapus Data Laundry")
    print("5. Hitung diskon")
    print("6. Keluar")
    print("-------------------------------------------------------------------")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        tambah_data()
    elif pilihan == "2":
        tampilkan_data()
    elif pilihan == "3":
        tampilkan_data()
        nomor = int(input("Masukkan nomor data yang ingin diubah: "))
        ubah_data(nomor)
    elif pilihan == "4":
        hapus_data()
    elif pilihan == "5":
        menu_diskon()      
    elif pilihan == "6":
        print(" Terima kasih! Program Laundry Sepatu selesai.")
        break
    else:
        print(" Pilihan tidak valid!")
