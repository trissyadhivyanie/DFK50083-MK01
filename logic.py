from datetime import datetime

def sahkan_input(nama, nokp):

    if nama.strip() == "":
        return False, "Nama tidak boleh kosong."

    if len(nokp) != 12 or not nokp.isdigit():
        return False, "Nombor kad pengenalan mestilah 12 digit angka."

    try:
        datetime.strptime(nokp[:6], "%y%m%d")
    except ValueError:
        return False, "6 digit pertama No. KP mestilah tarikh yang sah (YYMMDD)."

    return True, ""


def dapatkan_nama_berformat(nama, nokp):

    digit_akhir = int(nokp[-1])

    if digit_akhir % 2 == 1:
        gelaran = "Encik"
    else:
        gelaran = "Cik"

    return f"{gelaran} {nama}"


def kira_umur(nokp):

    yy = int(nokp[:2])
    mm = int(nokp[2:4])

    sekarang = datetime.now()

    tahun_semasa = sekarang.year
    bulan_semasa = sekarang.month

    if yy <= tahun_semasa % 100:
        tahun_lahir = 2000 + yy
    else:
        tahun_lahir = 1900 + yy

    jumlah_bulan = (tahun_semasa * 12 + bulan_semasa) - (tahun_lahir * 12 + mm)

    tahun = jumlah_bulan // 12
    bulan = jumlah_bulan % 12

    return f"Anda berumur {tahun} tahun {bulan} bulan"