# Tugas nomor 18 - Pola dua sisi bintang yang menyempit dan melebar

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
lebar = 2 * n - 1

for baris in range(2 * n - 1):
    if baris == 0 or baris == 2 * n - 2:
        # Baris paling atas dan bawah penuh.
        for kolom in range(lebar):
            print("*", end="")
    else:
        # Dua kelompok bintang di sisi kiri dan kanan.
        tingkat = min(baris, 2 * n - 2 - baris)
        jumlah_sisi = n - tingkat
        for kolom in range(lebar):
            if kolom < jumlah_sisi or kolom >= lebar - jumlah_sisi:
                print("*", end="")
            else:
                print(" ", end="")
    print()
