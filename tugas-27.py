# Tugas 27 - Pola tiga bentuk bintang
# Jalankan: python tugas-27.py

def main():
    while True:
        try:
            n = int(input("Masukkan tinggi pola (bilangan bulat > 0): "))
            if n > 0:
                break
            print("Input harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    # Tiga bagian pola: bentuk kiri, garis/bentuk tengah, dan bentuk kanan.
    lebar = 6 * n + 3
    tengah_kiri = n
    tengah = 3 * n + 1
    tengah_kanan = 5 * n + 2

    for baris in range(n):
        posisi = set()

        # Bentuk kiri dan kanan berkembang dari puncak ke arah luar.
        for pusat in (tengah_kiri, tengah_kanan):
            posisi.add(pusat)
            if baris == 1:
                posisi.update({pusat - 1, pusat + 1})
            elif baris > 1:
                posisi.update({pusat - baris, pusat + baris})

        # Bentuk tengah berupa garis vertikal, lalu melebar di bagian bawah.
        posisi.add(tengah)
        if baris >= n - 2:
            posisi.update({tengah - 1, tengah + 1})

        for kolom in range(lebar):
            print("*" if kolom in posisi else " ", end=" ")
        print()


if __name__ == "__main__":
    main()
