# Aplikasi Manajemen Matakuliah 

**Rifka Priseilla Br Silitonga**
**123140024 - RA**

**Deskripsi**
Aplikasi API sederhana untuk mengelola data matakuliah (CRUD) menggunakan Pyramid, SQLAlchemy, dan Alembic.
Proyek ini dibuat untuk tugas praktikum dan dilengkapi dengan migrasi, seed data, dan dokumentasi lengkap.

---
## Struktur Project (ringkasan)
```
pyramid_matakuliah/
├── alembic.ini
── README.md
├── requirements.txt
├── development.ini
├── src/
│   └── pyramid_matakuliah/
│       ├── __init__.py
│       ├── db.py
│       ├── models.py
│       ├── routes.py
│       ├── views.py
│       └── scripts/
│           └── seed.py
└── alembic/
├── env.py
└── versions/
└── 0001_create_matakuliah_table.py
```

---
## Persyaratan
- Python 3.8+
- Virtual environment (disarankan)
- Untuk praktikum: SQLite sudah mencukupi (default)

      ---
## Instalasi & Setup
1. Buat virtual environment dan aktifkan:
```bash
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate    # Windows (PowerShell/CMD)
```
2. Install dependensi:
```bash
pip install -r requirements.txt
```
3. (Opsional) Ubah `development.ini` atau export environment variable `DATABASE_URL` jika ingin menggunakan DB selain SQLite.

---
## Migrasi Database (Alembic)
File alembic telah disertakan. Pastikan `sqlalchemy.url` pada `alembic.ini` atau `development.ini` menunjuk ke database yang benar.
```bash
# jika alembic belum diinit, cukup jalankan:
alembic upgrade head
```
Jika menggunakan SQLite default: `sqlite:///dev.db`

---
## Menambahkan Data Awal (seed)
```bash
python src/pyramid_matakuliah/scripts/seed.py
```
Perintah di atas akan membuat tabel jika belum ada dan menambahkan 3 matakuliah contoh.

---
## Menjalankan Server
```bash
# menggunakan pserve (Pyramid)
pserve development.ini
```
Server default berjalan pada :6543 (http://localhost:6543)

---
## API Endpoints
Semua endpoint menggunakan base `/api/matakuliah`.

1. Get All Matakuliah
```bash
curl -X GET http://localhost:6543/api/matakuliah
```
Response contoh:
      ```json
      {
        "matakuliahs": [
          {
            "id": 1,
            "kode_mk": "IF101",
            "nama_mk": "Algoritma dan Pemrograman",
            "sks": 3,
            "semester": 1
          }
        ]
      }
      ```

2. Get Matakuliah by ID
      ```bash
      curl -X GET http://localhost:6543/api/matakuliah/1
      ```

3. Create Matakuliah
      ```bash
      curl -X POST http://localhost:6543/api/matakuliah \
      -H "Content-Type: application/json" \
      -d '{"kode_mk":"IF301","nama_mk":"Jaringan Komputer","sks":3,"semester":5}'
      ```

4. Update Matakuliah
      ```bash
      curl -X PUT http://localhost:6543/api/matakuliah/1 \
      -H "Content-Type: application/json" \
      -d '{"nama_mk":"Algoritma Lanjut","sks":4}'
      ```

5. Delete Matakuliah
      ```bash
      curl -X DELETE http://localhost:6543/api/matakuliah/1
      ```

      ---
## Testing
      1. Jalankan migrasi `alembic upgrade head`.
      2. Jalankan `seed.py` untuk memasukkan 3 data awal.
      3. Gunakan curl atau Postman untuk menguji setiap endpoint dan verifikasi response JSON.

     
     
