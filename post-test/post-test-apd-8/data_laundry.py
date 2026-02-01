from prettytable import PrettyTable

laundry_sepatu = {}
nomor_urut = 1

def tampilkan_data () :
    print ("===== DATA LAUNDRY SEPATU =====")
    if not laundry_sepatu :
        print (" Belum Ada Data ")
    else :
       table = PrettyTable()
       table.field_names = ["No", "Nama", "Jenis Sepatu", "Layanan", "Harga", "Status"]

       for nomor, data in laundry_sepatu.items():
            table.add_row([
                nomor,
                data['nama'],
                data['jenis_sepatu'],
                data['layanan'],
                f"Rp{data['harga']}",
                data['status']
                  ])
            
        
       print(table)
    
def tambah_data():
    global nomor_urut
    print("===== TAMBAH DATA LAUNDRY =====")
    nama = input("Masukkan nama pelanggan: ")
    jenis_sepatu = input("Masukkan jenis sepatu (Sneakers/Boots/Sandal): ")
    layanan = input("Masukkan jenis layanan (Cuci Biasa/Deep Clean/Repaint): ")

    if layanan.lower() == "cuci biasa":
        harga = 30000
    elif layanan.lower() == "deep clean":
        harga = 50000
    elif layanan.lower() == "repaint":
        harga = 70000
    else:
        print("Layanan tidak dikenali, harga diset Rp0.")
        harga = 0

    status = "Proses"
    laundry_sepatu[nomor_urut] = ({
        "nama": nama,
        "jenis_sepatu": jenis_sepatu,
        "layanan": layanan,
        "harga": harga,
        "status": status
    })
    nomor_urut += 1
    print(" Data berhasil ditambahkan!")

def ubah_data(index):
    if index in laundry_sepatu:
        status_baru = input("Masukkan status baru: ")
        laundry_sepatu[index]["status"] = status_baru
        print("Status berhasil diubah!")
    else:
        print("Data tidak ditemukan!")

def hapus_data():
    tampilkan_data()
    print("===== HAPUS DATA LAUNDRY =====")
    index = int(input("Masukkan nomor data yang ingin dihapus: "))
    if index in laundry_sepatu:
        deleted = laundry_sepatu.pop(index)
        print(f"Data untuk {deleted['nama']} berhasil dihapus!")
    else:
        print("Nomor tidak valid!")