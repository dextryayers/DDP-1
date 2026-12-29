# Tugas nomor 20 - Persegi dengan sisi penuh dan isi bintang berjarak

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
    if baris == 0 or baris == n - 1:
        for kolom in range(n):
            print("*", end="")
    else:
        # Isi mengikuti contoh PDF: bintang dan spasi secara bergantian.
        for kolom in range(n - 1):
            if kolom % 2 == 0:
                print("*", end="")
            else:
                print(" ", end="")
    print()
