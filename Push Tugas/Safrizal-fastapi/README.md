# Task Management REST API (FastAPI)

Backend service dasar berbasis HTTP REST API untuk mengelola daftar tugas (*in-memory*) menggunakan Python dan FastAPI.

## Fitur Utama
- Operasi CRUD lengkap (`GET`, `POST`, `PUT`, `DELETE`)
- Validasi skema data request & response dengan Pydantic (`BaseModel`)
- HTTP Status Codes sesuai standar (`200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`)
- Dokumentasi interaktif otomatis melalui Swagger UI (`/docs`)

## Daftar Endpoint

| Method | Endpoint | Deskripsi | Status Sukses | Status Error |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/tasks` | Mengambil seluruh daftar tugas | `200 OK` | - |
| `GET` | `/tasks/{task_id}` | Mengambil detail 1 tugas berdasarkan ID | `200 OK` | `404 Not Found` |
| `POST` | `/tasks` | Membuat tugas baru | `201 Created` | `400 Bad Request` |
| `PUT` | `/tasks/{task_id}` | Memperbarui judul, deskripsi, atau status tugas | `200 OK` | `400 Bad Request`, `404 Not Found` |
| `DELETE` | `/tasks/{task_id}` | Menghapus tugas berdasarkan ID | `200 OK` | `404 Not Found` |

## Cara Menjalankan

1. Pasang dependensi:
   ```bash
   python -m pip install -r requirements.txt
   ```
2. Jalankan server lokal:
   ```bash
   python -m uvicorn main:app --reload
   ```
3. Buka Swagger UI di browser:
   `http://127.0.0.1:8000/docs`