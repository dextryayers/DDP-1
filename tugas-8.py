# Tugas nomor 8 - Persegi angka berongga
# Angka mengikuti urutan modulo 10 di sepanjang sisi persegi.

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
    for kolom in range(n):
        if baris == 0 or baris == n - 1 or kolom == 0 or kolom == n - 1:
            angka = (baris + kolom + 1) % 10
            print(angka, end=" ")
        else:
            print("  ", end="")
    print()
