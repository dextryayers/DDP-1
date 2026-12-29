# Tugas nomor 14 - Segitiga bintang rata kiri (bertambah)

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


# Pola nomor 14 pada PDF sama dengan pola nomor 11.
n = baca_ukuran()

for baris in range(n):
    for kolom in range(n):
        if kolom <= baris:
            print("*", end="")
    print()
