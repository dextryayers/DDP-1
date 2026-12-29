# Tugas nomor 16 - Piramida bintang

def baca_ukuran():
    """Membaca ukuran pola berupa integer positif."""
    while True:
        try:
            n = int(input("Masukkan ukuran pola (integer > 0): "))
            if n > 0:
                return n
            print("Ukuran harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")


n = baca_ukuran()
lebar = 2 * n - 1

for baris in range(n):
    awal_bintang = n - 1 - baris
    akhir_bintang = n + baris
    for kolom in range(lebar):
        if awal_bintang <= kolom < akhir_bintang:
            print("*", end="")
        else:
            print(" ", end="")
    print()
