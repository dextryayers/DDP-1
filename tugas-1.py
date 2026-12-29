"""Tugas nomor 1: segitiga angka menurun ke kanan."""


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

    for baris in range(n):
        print("  " * baris, end="")

        for angka in range(n - baris, 0, -1):
            print(angka, end=" ")

        print()


if __name__ == "__main__":
    main()
