def merge_sort_simple(arr):
    """
    Fungsi untuk mengurutkan array menggunakan Merge Sort

    Parameter:
    arr = list/array yang mau diurutkan, contoh: [5, 2, 8, 1]
    """

    # BASE CASE: Jika array punya 0 atau 1 elemen, sudah terurut!
    if len(arr) <= 1:
        return arr

    # DIVIDE
    # Cari titik tengah
    tengah = len(arr) // 2  # '//' adalah pembagian bulat, contoh: 5//2 = 2

    # Bagi array jadi dua bagian: kiri dan kanan
    bagian_kiri = arr[:tengah]   # ambil dari awal sampai sebelum tengah
    bagian_kanan = arr[tengah:]  # ambil dari tengah sampai akhir

    print(f"Bagi: {arr} -> Kiri: {bagian_kiri}, Kanan: {bagian_kanan}")

    # CONQUER
    # REKURSIF untuk bagian kiri dan kanan
    bagian_kiri_terurut = merge_sort_simple(bagian_kiri)
    bagian_kanan_terurut = merge_sort_simple(bagian_kanan)

    # COMBINE
    # Gabungkan dua bagian yang sudah terurut
    return gabung(bagian_kiri_terurut, bagian_kanan_terurut)


def gabung(kiri, kanan):
    """
    Fungsi untuk menggabungkan DUA LIST TERURUT menjadi SATU LIST TERURUT

    Contoh:
    kiri = [2, 7], kanan = [4, 9]
    hasil = [2, 4, 7, 9]
    """
    hasil = []  # List kosong untuk menampung hasil gabungan
    i = 0  # Pointer untuk list kiri
    j = 0  # Pointer untuk list kanan

    print(f"  Gabungkan: {kiri} dan {kanan}")

    # Bandingkan elemen satu per satu dari kiri dan kanan
    while i < len(kiri) and j < len(kanan):
        if kiri[i] < kanan[j]:
            # Jika elemen kiri lebih kecil, masukkan ke hasil
            hasil.append(kiri[i])
            i += 1  # Geser pointer kiri
        else:
            # Jika elemen kanan lebih kecil/sama, masukkan ke hasil
            hasil.append(kanan[j])
            j += 1  # Geser pointer kanan

    # Jika masih ada sisa di kiri, masukkan semua
    while i < len(kiri):
        hasil.append(kiri[i])
        i += 1

    # Jika masih ada sisa di kanan, masukkan semua
    while j < len(kanan):
        hasil.append(kanan[j])
        j += 1

    print(f"  Hasil gabung: {hasil}")
    return hasil


print("CONTOH 1: Urutkan [5, 2, 8, 1]")
print("-" * 50)
data = [5, 2, 8, 1]
print(f"Data awal: {data}")
hasil_merge = merge_sort_simple(data)
print(f"\nHasil akhir: {hasil_merge}")

print("\n")
print("CONTOH 2: Urutkan [38, 27, 43, 3, 9, 82, 10]")
print("-" * 50)
data2 = [38, 27, 43, 3, 9, 82, 10]
print(f"Data awal: {data2}")
hasil_merge2 = merge_sort_simple(data2)
print(f"\nHasil akhir: {hasil_merge2}")
