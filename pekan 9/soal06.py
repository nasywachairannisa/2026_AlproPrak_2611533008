

jadwal = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"]
}

hari_terbanyak = ""
jumlah_terbanyak = 0

for hari, matkul in jadwal.items():
    jumlah = len(matkul)

    if jumlah > jumlah_terbanyak:
        jumlah_terbanyak = jumlah
        hari_terbanyak = hari

print("Hari tersibuk:", hari_terbanyak,
      "(" + str(jumlah_terbanyak) + " mata kuliah)")

cari_matkul = input("Masukkan nama mata kuliah: ")

jumlah_hari = 0

for hari, matkul in jadwal.items():
    if cari_matkul in matkul:
        jumlah_hari += 1

print(cari_matkul + ":", jumlah_hari, "hari")
