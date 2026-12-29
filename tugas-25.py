# Tugas nomor 25 - Pola berlian bintang di dalam persegi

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


# Pola nomor 25 pada PDF sama dengan pola nomor 24.
n = baca_ukuran()

for baris in range(n):
    for kolom in range(n):
        if baris == 0 or baris == n - 1:
            print("*", end="")
        else:
            jarak = min(baris, n - 1 - baris)
            if kolom == jarak or kolom == n - 1 - jarak:
                print("*", end="")
            else:
                print(" ", end="")
    print()
