# Tugas 33 - Segitiga binary / pangkat dua
# Jalankan: python tugas-33.py

def main():
    while True:
        try:
            n = int(input("Masukkan jumlah baris (bilangan bulat > 0): "))
            if n > 0:
                break
            print("Input harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    for baris in range(n):
        nilai = [2 ** pangkat for pangkat in range(baris + 1)]
        nilai += [2 ** pangkat for pangkat in range(baris - 1, -1, -1)]
        print("    " * (n - baris - 1), end="")
        for angka in nilai:
            print(f"{angka:>4}", end="")
        print()


if __name__ == "__main__":
    main()
