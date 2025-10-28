def hitung_luas_persegi(sisi): # Implementasi oleh anggota 
    print(f"Menghitung luas persegi dengan sisi {sisi}...") 
    return print(sisi * sisi)

def hitung_luas_segitiga(alas, tinggi):
    print(f"Menghitung volume persegi dengan alas: {alas} dan tinggi: {tinggi}")
    return print(0.5 * alas * tinggi)

def main():
    hitung_luas_segitiga(10, 5)
    hitung_luas_persegi(999)
    print("Selamat datang di Kalkulator Bangun Datar!")

main()