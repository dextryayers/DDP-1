"""Tugas nomor 5: dua segitiga angka yang melebar jaraknya ke bawah."""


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
    """Mencetak kelompok angka dengan satu spasi antarangka."""
    pertama = True
    for angka in range(awal, akhir, langkah):
        if not pertama:
            print(" ", end="")
        print(angka, end="")
        pertama = False


def main():
    n = baca_bilangan_positif()

    for baris in range(1, n + 1):
        if baris == 1:
            # Baris pertama merupakan bentuk terlebar.
            jumlah_kiri = n
            jumlah_kanan = n - 1
            jumlah_spasi = 1 if n > 1 else 0
        else:
            jumlah_kiri = n - baris + 1
            jumlah_kanan = jumlah_kiri
            jumlah_spasi = 4 * (baris - 1) - 1

        # Kelompok kiri: 1, 2, 3, ...
        cetak_kelompok(1, jumlah_kiri + 1, 1)
        print(" " * jumlah_spasi, end="")

        # Kelompok kanan: ... 3, 2, 1.
        cetak_kelompok(jumlah_kanan, 0, -1)
        print()


if __name__ == "__main__":
    main()
