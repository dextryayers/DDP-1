# Tugas 30 - Segitiga angka menurun dari kanan ke kiri
# Jalankan: python tugas-30.py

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
        print("  " * (n - baris), end="")
        for angka in range(baris, 0, -1):
            print(angka, end=" " if angka > 1 else "")
        print()


if __name__ == "__main__":
    main()
