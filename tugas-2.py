"""Tugas nomor 2: segitiga angka naik berbentuk piramida."""


def baca_bilangan_positif():
    while True:
        try:
            n = int(input("Masukkan angka integer > 0: "))
            if n > 0:
                return n
            print("Angka harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")


def main():
    n = baca_bilangan_positif()

    for baris in range(1, n + 1):
        print("  " * (n - baris), end="")

        # Bagian kiri: dari angka baris turun sampai 1.
        for angka in range(baris, 0, -1):
            print(angka, end=" ")

        # Bagian kanan: dari 2 naik kembali sampai angka baris.
        for angka in range(2, baris + 1):
            print(angka, end=" ")

        print()


if __name__ == "__main__":
    main()
