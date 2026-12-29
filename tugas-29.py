# Tugas 29 - Segitiga angka menurun dengan indentasi
# Jalankan: python tugas-29.py

def main():
    while True:
        try:
            n = int(input("Masukkan jumlah baris (bilangan bulat > 0): "))
            if n > 0:
                break
            print("Input harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    for baris in range(n, 0, -1):
        print("  " * (n - baris), end="")
        for angka in range(1, baris + 1):
            print(angka, end=" " if angka < baris else "")
        print()


if __name__ == "__main__":
    main()
