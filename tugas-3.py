"""Tugas nomor 3: segitiga angka menurun berbentuk piramida terbalik."""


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
        angka_terbesar = n - baris
        print("  " * baris, end="")

        # Bagian kiri: menurun sampai 1.
        for angka in range(angka_terbesar, 0, -1):
            print(angka, end=" ")

        # Bagian kanan: menaik kembali mulai dari 2.
        for angka in range(2, angka_terbesar + 1):
            print(angka, end=" ")

        print()


if __name__ == "__main__":
    main()
