# Tugas nomor 9 - Pola angka berbentuk jam pasir/berlian
# Baris atas dan bawah penuh; bagian tengah membentuk dua diagonal.

def baca_ukuran():
    """Membaca ukuran pola berupa integer positif."""
    while True:
        try:
            n = int(input("Masukkan ukuran pola (integer > 0): "))
            if n > 0:
                return n
            print("Ukuran harus lebih besar dari 0.")
        except ValueError:
            print("Input harus berupa bilangan bulat.")


n = baca_ukuran()

for baris in range(n):
    if baris == 0 or baris == n - 1:
        batas = range(n)
        for kolom in batas:
            print((baris + kolom + 1) % 10, end=" ")
    else:
        jarak = min(baris, n - 1 - baris)
        kiri = jarak
        kanan = n - 1 - jarak
        for kolom in range(n):
            if kolom == kiri or kolom == kanan:
                print((baris + kolom + 1) % 10, end=" ")
            else:
                print("  ", end="")
    print()
