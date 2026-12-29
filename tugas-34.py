# Tugas 34 - Segitiga Pascal
# Jalankan: python tugas-34.py

def main():
    while True:
        try:
            n = int(input("Masukkan jumlah baris (bilangan bulat > 0): "))
            if n > 0:
                break
            print("Input harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    baris_sebelumnya = []
    for indeks in range(n):
        baris_sekarang = [1] * (indeks + 1)

        for kolom in range(1, indeks):
            baris_sekarang[kolom] = (
                baris_sebelumnya[kolom - 1] + baris_sebelumnya[kolom]
            )

        print(" " * (n - indeks - 1), end="")
        print(" ".join(str(angka) for angka in baris_sekarang))
        baris_sebelumnya = baris_sekarang


if __name__ == "__main__":
    main()
