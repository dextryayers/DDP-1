# Tugas nomor 17 - Pola berlian/piramida atas dan bawah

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

# Tinggi total adalah 2*n-1: membesar lalu mengecil.
for baris in range(2 * n - 1):
    if baris < n:
        tingkat = baris
    else:
        tingkat = 2 * n - 2 - baris

    awal_bintang = n - 1 - tingkat
    akhir_bintang = n + tingkat
    for kolom in range(lebar):
        if awal_bintang <= kolom < akhir_bintang:
            print("*", end="")
        else:
            print(" ", end="")
    print()
