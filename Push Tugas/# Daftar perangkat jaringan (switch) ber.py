import json
import os

# Pengaturan awal (daftar switch default)
DEFAULT_SWITCHES = [
    "ARUBA 1830 24P - BPEA",
    "ARUBA 1830 24P - PABX",
    "ARUBA 1830 24P - Perpustakaan",
    "Cisco Catalis 2960 48P - Lab Aplikasi",
    "Cisco Catalys - Lorong Lab Kelas FKIP lt.3",
    "Cisco CBS220 24P - Vokasi Bank Mini",
    "Cisco CBS220-24T - Lorong Kelas FH lt.3",
    "Cisco SG200-18P - Lorong Dekanat FH",
    "Cisco SG 220 24P - Data Center",
    "Cisco SG300 24P - GWS lt.2",
    "Cisco SG300 24P - GWS lt.6",
    "Cisco SG300 24P - GWS lt.8",
    "Cisco SG 300 24P - GWS lt.9",
    "Cisco SG300 24P - Ruang Direktur"
]

NAMA_FILE = "daftar_switch.json"


def muat_data():
  if os.path.exists(NAMA_FILE):
    with open(NAMA_FILE, "r", encoding="utf-8") as file:
      return json.load(file)
  return DEFAULT_SWITCHES.copy()


def simpan_ke_file(daftar_switch):
  with open(NAMA_FILE, "w", encoding="utf-8") as file:
    json.dump(sorted(daftar_switch), file, indent=2, ensure_ascii=False)


def tampilkan_daftar(daftar_switch):
  print("\n=== DAFTAR SWITCH ===")
  if not daftar_switch:
    print("(Belum ada data switch)")
    return

  for nomor, nama in enumerate(sorted(daftar_switch), start=1):
    print(f"{nomor}. {nama}")
  print(f"Total: {len(daftar_switch)} switch\n")


def main():
  switches = muat_data()

  while True:
    print("\nPilih menu:")
    print("1. Tambah nama switch (input)")
    print("2. Lihat semua switch (output)")
    print("3. Cari switch berdasarkan kata kunci")
    print("4. Hapus switch")
    print("5. Kembalikan ke pengaturan awal (reset)")
    print("6. Simpan & keluar")

    pilihan = input("Masukkan pilihan (1-6): ").strip()

    if pilihan == "1":
      print(
          "Ketik nama switch (contoh: ARUBA 1830 24P - BPEA) atau 'selesai'"
          " untuk kembali:"
      )
      while True:
        nama_switch = input("Nama switch: ").strip()
        if nama_switch.lower() == "selesai":
          break
        if nama_switch:
          switches.append(nama_switch)
          print(f"  [OK] '{nama_switch}' ditambahkan.")
        else:
          print("  [!] Nama switch tidak boleh kosong.")

    elif pilihan == "2":
      tampilkan_daftar(switches)

    elif pilihan == "3":
      kata_kunci = (
          input("Masukkan kata kunci (misal: Cisco, GWS, lt.3): ").strip().lower()
      )
      hasil = [s for s in switches if kata_kunci in s.lower()]
      print(f"\nHasil pencarian '{kata_kunci}':")
      if hasil:
        for i, item in enumerate(hasil, start=1):
          print(f"  {i}. {item}")
      else:
        print("  Tidak ditemukan.")

    elif pilihan == "4":
      tampilkan_daftar(switches)
      if switches:
        try:
          indeks = int(input("Masukkan nomor switch yang ingin dihapus: "))
          terurut = sorted(switches)
          if 1 <= indeks <= len(terurut):
            dihapus = terurut[indeks - 1]
            switches.remove(dihapus)
            print(f"  [OK] '{dihapus}' dihapus.")
          else:
            print("  [!] Nomor tidak valid.")
        except ValueError:
          print("  [!] Masukkan angka yang valid.")

    elif pilihan == "5":
      konfirmasi = (
          input(
              "Yakin ingin mengembalikan ke pengaturan awal? Semua perubahan"
              " akan ditimpa (y/n): "
          )
          .strip()
          .lower()
      )
      if konfirmasi == "y":
        switches = DEFAULT_SWITCHES.copy()
        simpan_ke_file(switches)
        print("  [OK] Daftar switch telah dikembalikan ke pengaturan awal.")
      else:
        print("  Dibatalkan.")

    elif pilihan == "6":
      simpan_ke_file(switches)
      print(f"Data tersimpan ke '{NAMA_FILE}'. Program selesai.")
      break

    else:
      print("Pilihan tidak dikenali, silakan pilih 1-6.")


if __name__ == "__main__":
  main()