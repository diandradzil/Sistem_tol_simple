truck = ["15000", "trk"]
mobil = ["10000", "mbl"]
motor = ["5000", "mtr"]

def BeriDiskon(kendaraan):
    harga_dasar = float(kendaraan[0])
    match kendaraan[1]:
        case "trk":
            return harga_dasar - harga_dasar * 0.3
        case "mbl":
            return harga_dasar - harga_dasar * 0.6
        case "mtr":
            return harga_dasar - harga_dasar * 0.9

print(f"Ini harga diskon spesial truk {BeriDiskon(truck)}")
print(f"Ini harga diskon spesial mobil {BeriDiskon(mobil)}")
print(f"Ini harga diskon spesial motor {BeriDiskon(motor)}")