"""Tugas nomor 4: dua segitiga angka yang bertemu di baris terakhir."""


def baca_bilangan_positif():
    while True:
        try:
            n = int(input("Masukkan angka integer > 0: "))
            if n > 0:
                return n
            print("Angka harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")


def cetak_kelompok(awal, akhir, langkah):
    pertama = True
    for angka in range(awal, akhir, langkah):
        if not pertama:
            print(" ", end="")
        print(angka, end="")
        pertama = False


def main():
    n = baca_bilangan_positif()

    for baris in range(1, n + 1):
        cetak_kelompok(1, baris + 1, 1)

        if baris < n:
            jumlah_spasi = 4 * (n - baris) - 1
            angka_kanan_terbesar = baris
        else:
            jumlah_spasi = 1 if n > 1 else 0
            angka_kanan_terbesar = n - 1

        print(" " * jumlah_spasi, end="")

        cetak_kelompok(angka_kanan_terbesar, 0, -1)
        print()


if __name__ == "__main__":
    main()
