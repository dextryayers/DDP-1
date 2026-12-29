# Tugas 28 - Segitiga angka naik
# Jalankan: python tugas-28.py

def main():
    while True:
        try:
            n = int(input("Masukkan jumlah baris (bilangan bulat > 0): "))
            if n > 0:
                break
            print("Input harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    for baris in range(1, n + 1):
        for angka in range(1, baris + 1):
            print(angka, end=" " if angka < baris else "")
        print()


if __name__ == "__main__":
    main()
