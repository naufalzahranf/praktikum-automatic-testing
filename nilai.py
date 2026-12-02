
def hitung_nilai_akhir(tugas, uts, uas):
    # Validasi nilai harus berada di rentang 0 sampai 100
    if not (0 <= tugas <= 100 and 0 <= uts <= 100 and 0 <= uas <= 100):
        return "Error: Nilai tidak valid"

    # Perbaikan floating-point precision
    nilai_akhir = (3 * tugas + 3 * uts + 4 * uas) / 10

    # Menentukan status kelulusan
    if nilai_akhir >= 60:
        return "Lulus"
    else:
        return "Tidak Lulus"
