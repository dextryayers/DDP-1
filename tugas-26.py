# Tugas 26 - Pola bintang simetris
# Jalankan: python tugas-26.py

def main():
    while True:
        try:
            n = int(input("Masukkan ukuran pola (bilangan bulat > 0): "))
            if n > 0:
                break
            print("Input harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")

    for baris in range(n):
        lapisan = min(baris, n - 1 - baris)
        if baris == 0 or baris == n - 1:
            posisi_bintang = set(range(n))
        else:
            posisi_bintang = {0, lapisan, n - 1 - lapisan, n - 1}

        for kolom in range(n):
            if kolom in posisi_bintang:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


if __name__ == "__main__":
    main()
