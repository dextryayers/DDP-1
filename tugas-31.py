# Tugas 31 - Pola alfabet zig-zag
# Huruf berjalan berurutan A-Z, lalu kembali ke A.
# Jalankan: python tugas-31.py

HURUF = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def main():
    while True:
        try:
            n = int(input("Masukkan ukuran tabel (bilangan bulat > 0): "))
            if n > 0:
                break
            print("Input harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    for baris in range(n):
        deret = [HURUF[(baris * n + kolom) % len(HURUF)] for kolom in range(n)]
        if baris % 2 == 1:
            deret.reverse()
        print(" ".join(deret))


if __name__ == "__main__":
    main()
