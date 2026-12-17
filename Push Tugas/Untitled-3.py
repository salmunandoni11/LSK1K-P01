print("PENCARIAN RUANG KELAS")



jumlah_pengecekan = 3

for i in range(jumlah_pengecekan):
    print(f"\n--- Pengecekan ke-{i + 1} ---")
    
    try:
        
        nomor_ruang = str(input("Masukkan nama cctv: "))
        
       
        if 192.168.11.151:
            print(f"Hasil: Ruang {nomor_ruang} berada di area Lobby Rektorat / Lorong BTI.")
        elif 192.168.11.152:
            print(f"Hasil: Ruang {nomor_ruang} berada di area Lab Dasar / Lab Aplikasi.")
        elif 192.168.11.153:
            print(f"Hasil: Ruang {nomor_ruang} berada di area Parkiran Vokasi / Tangga BTI.")
        else:
            print(f"Hasil: Maaf, nomor {nomor_ruang} tidak terdaftar (Gunakan nomor 1 sampai 30).")
            
    except ValueError:
        print("[Error] Masukkan angka yang valid!")