# Tugas 32 - Pola alfabet spiral searah jarum jam
# Jalankan: python tugas-32.py

HURUF = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def main():
    while True:
        try:
            n = int(input("Masukkan ukuran matriks (bilangan bulat > 0): "))
            if n > 0:
                break
            print("Input harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    matriks = [[""] * n for _ in range(n)]
    arah_baris = [0, 1, 0, -1]
    arah_kolom = [1, 0, -1, 0]
    baris = kolom = arah = 0

    for nomor in range(n * n):
        matriks[baris][kolom] = HURUF[nomor % len(HURUF)]

        berikut_baris = baris + arah_baris[arah]
        berikut_kolom = kolom + arah_kolom[arah]

        if (not (0 <= berikut_baris < n and 0 <= berikut_kolom < n)
                or matriks[berikut_baris][berikut_kolom] != ""):
            arah = (arah + 1) % 4
            berikut_baris = baris + arah_baris[arah]
            berikut_kolom = kolom + arah_kolom[arah]

        baris, kolom = berikut_baris, berikut_kolom

    for baris_matriks in matriks:
        print(" ".join(baris_matriks))


if __name__ == "__main__":
    main()
