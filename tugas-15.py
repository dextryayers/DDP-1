# Tugas nomor 15 - Segitiga bintang terbalik berbentuk piramida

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
    for kolom in range(lebar):
        if baris <= kolom < lebar - baris:
            print("*", end="")
        else:
            print(" ", end="")
    print()
