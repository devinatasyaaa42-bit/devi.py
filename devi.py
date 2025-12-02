# Data nilai 3 siswa
siswa = {
    "Siswa 1": [80, 90, 70],
    "Siswa 2": [75, 78, 72],
    "Siswa 3": [90, 92, 88]
}

# Fungsi menentukan grade
def get_grade(rata):
    if rata >= 90:
        return "A"
    elif rata >= 80:
        return "B"
    elif rata >= 75:
        return "C"
    else:
        return "D"

# Proses menggunakan for loop
for nama, nilai in siswa.items():
    rata = sum(nilai) / len(nilai)
    grade = get_grade(rata)
    print(f"{nama} → Rata-rata: {rata:.2f}, Grade: {grade}")
