import os
import platform

def clear_screen():
    os.system('cls')

def display_menu():
    clear_screen()
    print("+----------------------------------------------+")
    print("�          APLIKASI GUI DI CMD WINDOWS        �")
    print("�----------------------------------------------�")
    print("�  [1] Lihat Data                             �")
    print("�  [2] Tambah Data                            �")
    print("�  [3] Hapus Data                             �")
    print("�  [4] Pengaturan                             �")
    print("�  [5] Tentang                                �")
    print("�  [6] Keluar                                 �")
    print("+----------------------------------------------+")
    print("\n")

def view_data():
    clear_screen()
    print("+----------------------------------------------+")
    print("�                DAFTAR DATA                   �")
    print("�----------------------------------------------�")
    print("�  No.  Nama               Usia    Kota        �")
    print("�  ------------------------------------------  �")
    print("�  1.   Andi               25     Jakarta      �")
    print("�  2.   Budi               30     Bandung      �")
    print("�  3.   Citra              22     Surabaya     �")
    print("�  4.   Dedi               35     Medan        �")
    print("+----------------------------------------------+")
    input("\nTekan ENTER untuk kembali...")

def add_data():
    clear_screen()
    print("+----------------------------------------------+")
    print("�                TAMBAH DATA                   �")
    print("�----------------------------------------------�")
    nama = input("�  Nama     : ")
    usia = input("�  Usia     : ")
    kota = input("�  Kota     : ")
    print("�----------------------------------------------�")
    print(f"�  Data '{nama}' berhasil ditambahkan!       �")
    print("+----------------------------------------------+")
    input("\nTekan ENTER untuk kembali...")

def about():
    clear_screen()
    print("+----------------------------------------------+")
    print("�                  TENTANG                     �")
    print("�----------------------------------------------�")
    print(f"�  Sistem Operasi : {platform.system()}       �")
    print(f"�  Versi Python   : {platform.python_version()}�")
    print("�  Dibuat oleh    : Aplikasi GUI CMD          �")
    print("�  Versi          : 1.0                       �")
    print("+----------------------------------------------+")
    input("\nTekan ENTER untuk kembali...")

def main():
    while True:
        display_menu()
        choice = input("Pilih menu [1-6]: ")
        
        if choice == "1":
            view_data()
        elif choice == "2":
            add_data()
        elif choice == "3":
            clear_screen()
            print("+----------------------------------------------+")
            print("�                HAPUS DATA                    �")
            print("�----------------------------------------------�")
            print("�  Fitur ini dalam pengembangan...            �")
            print("+----------------------------------------------+")
            input("\nTekan ENTER untuk kembali...")
        elif choice == "4":
            clear_screen()
            print("+----------------------------------------------+")
            print("�               PENGATURAN                     �")
            print("�----------------------------------------------�")
            print("�  1. Tema Terang                              �")
            print("�  2. Tema Gelap                               �")
            print("�  3. Ukuran Font                              �")
            print("+----------------------------------------------+")
            input("\nTekan ENTER untuk kembali...")
        elif choice == "5":
            about()
        elif choice == "6":
            clear_screen()
            print("+----------------------------------------------+")
            print("�           TERIMA KASIH TELAH MENGGUNAKAN    �")
            print("�               APLIKASI KAMI                 �")
            print("+----------------------------------------------+")
            print("\nSampai jumpa kembali!")
            break
        else:
            print("\nPilihan tidak valid! Silakan pilih 1-6.")
            input("Tekan ENTER untuk melanjutkan...")

if __name__ == "__main__":
    main()