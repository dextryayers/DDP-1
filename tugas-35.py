# Tugas 35 - Tabel penjumlahan dan perkalian
# Jalankan: python tugas-35.py

def cetak_tabel(ukuran, operator):
    lebar = max(3, len(str(ukuran * ukuran)) + 1)
    simbol = "+" if operator == "tambah" else "*"

    print(f"{simbol:>{lebar}} |", end="")
    for kolom in range(1, ukuran + 1):
        print(f"{kolom:>{lebar}}", end="")
    print()
    print("-" * (lebar * (ukuran + 1) + 2))

    for baris in range(1, ukuran + 1):
        print(f"{baris:>{lebar}} |", end="")
        for kolom in range(1, ukuran + 1):
            hasil = baris + kolom if operator == "tambah" else baris * kolom
            print(f"{hasil:>{lebar}}", end="")
        print()


def main():
    while True:
        try:
            n = int(input("Masukkan ukuran tabel (1-8, sesuai contoh PDF): "))
            if 1 <= n <= 8:
                break
            print("Masukkan angka dari 1 sampai 8.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    print("\nTABEL PENJUMLAHAN")
    cetak_tabel(n, "tambah")
    print("\nTABEL PERKALIAN")
    cetak_tabel(n, "kali")


if __name__ == "__main__":
    main()
