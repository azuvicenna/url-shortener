# FastAPI + PostgreSQL Starter Guide

Panduan singkat menjalankan proyek dari nol sampai server jalan.

---

## 1. Setup Environment

Buka terminal di folder proyek:

```powershell
# Buat virtual environment
python -m venv venv

# Aktifkan (Windows)
.\venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn sqlalchemy psycopg2-binary alembic

# (Opsional) simpan daftar library
pip freeze > requirements.txt
```

---

## 2. Jalankan Database (Docker)

Pastikan file `docker-compose.yml` sudah ada.

```powershell
# Jalankan container database
docker-compose up -d

# Cek status container
docker ps
```

Status harus **Up**.

---

## 3. Setup Alembic (Migrasi Database)

```powershell
# Inisialisasi alembic
alembic init alembic
```

### ⚠️ Manual Step (Wajib)

Edit konfigurasi berikut:

**`alembic.ini`**
- Ubah `sqlalchemy.url` → koneksi PostgreSQL

**`alembic/env.py`**
- Import `sys` & `os`
- Import `Base` dan model
- Set:

```python
target_metadata = Base.metadata
```

Setelah selesai edit:

```powershell
# Generate migrasi dari models
alembic revision --autogenerate -m "Inisialisasi database"

# Terapkan ke database
alembic upgrade head
```

---

## 4. Jalankan Server

```powershell
uvicorn app.main:app --reload
```

---

## 5. Testing

Buka di browser:

- API Docs → http://127.0.0.1:8000/docs
- Endpoint contoh → http://127.0.0.1:8000/{kode_pendek}

---

## Perintah Berguna

### Start ulang database

```powershell
docker-compose start
```

### Update struktur tabel

```powershell
alembic revision --autogenerate -m "pesan perubahan"
alembic upgrade head
```

### Keluar virtual environment

```powershell
deactivate
```

---

## Struktur Folder

```
fastapi-url-shortener/
│
├── alembic/                 # Folder konfigurasi migrasi database
│   ├── versions/            # Tempat menyimpan file history migrasi
│   └── env.py               # Script konfigurasi lingkungan Alembic
│
├── app/                     # Source code utama aplikasi
│   ├── __init__.py          # Menandakan folder sebagai package Python
│   ├── database.py          # Koneksi SQLAlchemy & Session PostgreSQL
│   ├── main.py              # Entry point aplikasi & Inisialisasi FastAPI
│   ├── models.py            # Definisi tabel database (SQLAlchemy)
│   ├── routes.py            # Endpoint API (Create, Read, Update, Delete)
│   └── schemas.py           # Validasi data Request & Response (Pydantic)
│
├── .gitignore               # Daftar file/folder yang diabaikan oleh Git
├── alembic.ini              # Konfigurasi koneksi database untuk Alembic
├── docker-compose.yml       # Konfigurasi container PostgreSQL
├── pyproject.toml           # Config project, list library, & scripts
├── README.md                # Dokumentasi cara menjalankan proyek
└── requirements.txt         # Daftar library Python yang dibutuhkan
```