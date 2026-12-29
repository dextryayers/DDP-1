# Tugas nomor 19 - Persegi bintang dengan jarak dan baris berselang-seling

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

for baris in range(n):
    if baris % 2 == 1:
        print(" ", end="")
    for kolom in range(n):
        print("*", end="")
        if kolom < n - 1:
            print(" ", end="")
    print()
