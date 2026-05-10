def cari_3_terbaik(data):
    if len(data) < 3:
        raise ValueError("List harus minimal 3 elemen")
    unik = list(set(data))
    if len(unik) < 3:
        raise ValueError("Tidak ada 3 bilangan unik")
    unik.sort(reverse=True)
    return unik[:3]

angka = [10, 5, 8, 20, 20, 4, 15, 30, 12]
hasil = cari_3_terbaik(angka)
print(hasil)