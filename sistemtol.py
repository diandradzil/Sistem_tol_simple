from datetime import datetime

truck = ["15000", "trk"]
mobil = ["10000", "mbl"]
motor = ["5000", "mtr"]

# Mengambil waktu saat ini
waktu_sekarang = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

def BeriDiskon(kendaraan):
    harga_nominal = float(kendaraan[0])
    match kendaraan[1]:
        case "trk":
            return "TRUK", harga_nominal, harga_nominal * 0.7
        case "mbl":
            return "MOBIL", harga_nominal, harga_nominal * 0.4
        case "mtr":
            return "MOTOR", harga_nominal, harga_nominal * 0.1

print(f"{'='*40}")
print(f"       TOL MAKASSAR        ")
print(f"    WAKTU: {waktu_sekarang}    ")
print(f"{'='*40}")

for k in [truck, mobil, motor]:
    nama, asli, diskon = BeriDiskon(k)
    print(f"KENDARAAN : {nama}")
    print(f"NOMINAL   : Rp {asli:>8,.0f}")
    print(f"DISKON    : Rp {diskon:>8,.0f} (PROMO)")
    print(f"{'-'*40}")

print(f"     SALDO TERPOTONG OTOMATIS     ")
print(f"{'='*40}")