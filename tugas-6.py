"""Tugas nomor 6: segitiga angka berurutan dengan pola berulang 0-9."""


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
    angka = 1

    for baris in range(1, n + 1):
        print("  " * (n - baris), end="")

        # Setiap baris berisi 1, 3, 5, ... angka.
        for kolom in range(2 * baris - 1):
            print(angka % 10, end=" ")
            angka += 1

        print()


if __name__ == "__main__":
    main()
