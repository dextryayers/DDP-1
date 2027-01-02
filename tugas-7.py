# Tugas nomor 7 - Segitiga angka naik lalu turun
# Contoh n=8 menghasilkan baris terakhir: 8 9 0 1 2 3 4 5 4 3 2 1 0 9 8

def baca_ukuran():
    while True:
        try:
            n = int(input("Masukkan ukuran pola (integer > 0): "))
            if n > 0:
                return n
            print("Ukuran harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

n = baca_ukuran()

for baris in range(1, n + 1):
    for spasi in range(n - baris):
        print("  ", end="")

    for kolom in range(baris):
        print((baris + kolom) % 10, end=" ")

    for kolom in range(baris - 2, -1, -1):
        nilai = (baris + kolom) % 10
        print(nilai, end=" ")

    print()
