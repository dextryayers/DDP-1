# Tugas nomor 10 - Persegi huruf alfabet
# Huruf diisi berurutan dari A sampai Z, kemudian kembali ke A.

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
        indeks = (baris * n + kolom) % 26
        huruf = chr(ord("A") + indeks)
        print(huruf, end=" ")
    print()
