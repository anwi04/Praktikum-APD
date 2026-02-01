import os

def login():
    username = input("Username : ")
    password = input("Password : ")

    if username == "Laundry sepatu" and password == "247":
        print("Login berhasil")
        os.system('cls' if os.name == 'nt' else 'clear')
    else:
        print("Login gagal")
        exit()
