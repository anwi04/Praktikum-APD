def hitung_diskon(harga, persen_diskon):
    return harga - (harga * persen_diskon / 100)

def menu_diskon():
    try:
        harga = int(input("Masukkan harga asli: "))
        persen = int(input("Masukkan persen diskon: "))
        hasil = hitung_diskon(harga, persen)
        print(f"Harga setelah diskon: Rp{hasil}")
    except:
        print("Input harus angka!")
