Tugas: API Kasir Kantin dengan FastAPI, File, dan Logging

Buat aplikasi API sederhana untuk mencatat transaksi kantin. Aplikasi menerima data barang, menghitung total dan kembalian, lalu menyimpan transaksi berhasil ke file transaksi.txt. Gunakan logging untuk mencatat aktivitas penting dan kesalahan.

Fitur yang harus dibuat
1. Endpoint POST /transaksi untuk membuat transaksi.
2. Endpoint GET /transaksi untuk membaca riwayat transaksi dari file.
3. Validasi agar harga dan jumlah lebih dari nol, dan pembayaran tidak negatif.
4. Exception khusus PembayaranKurangError jika pembayaran kurang.
5. Penanganan error dengan kode status HTTP yang sesuai.
6. Logging untuk transaksi berhasil, input tidak valid, pembayaran kurang, dan kegagalan membaca atau menulis file.
7. Penyimpanan transaksi dalam format JSON Lines: satu objek JSON per baris.

Push tugas ke GitHub branch TUGAS-1 pada directory Pertemuan-1, dan buat directory sesuai nama anda, contoh sebagai berikut
Pertemuan-11 --> NAMA_MAHASISWA --> (content tugas)