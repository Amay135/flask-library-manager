# Flask Library Management System

Sistem manajemen perpustakaan sederhana yang dibangun menggunakan Python dan Flask. Proyek ini terbagi menjadi dua bagian utama:
1. **API Backend (`apix`)**: Sebuah RESTful API yang menangani operasi database menggunakan Flask-SQLAlchemy dan Flask-Marshmallow.
2. **Web Client (`client1`)**: Aplikasi frontend sederhana yang mengkonsumsi API tersebut menggunakan library `requests` untuk menampilkan antar muka kepada pengguna.

## Fitur

* **RESTful API**: Endpoints lengkap (GET, POST, PUT, PATCH, DELETE) untuk mengelola data.
* **Relasi Database**: Menggunakan SQLite untuk menyimpan data relasional antara *Publisher*, *Author*, dan *Book*.
* **Web Interface**: Antarmuka HTML sederhana untuk melihat daftar penulis, penerbit, serta melakukan operasi CRUD (Create, Read, Update, Delete) pada data penulis.

## Teknologi yang Digunakan

* **Bahasa:** Python 3.x
* **Backend Framework:** Flask, Flask-RESTful
* **Database & ORM:** SQLite, Flask-SQLAlchemy
* **Serialization:** Flask-Marshmallow, marshmallow-sqlalchemy
* **HTTP Client:** Requests

## Struktur Proyek

```text
flask-library-api-client
├── apix                 # Direktori Backend API
│   └── app.py           # Menjalankan RESTful API (Port 5000)
│   └── Instance         # Berisi library.db (dibuat otomatis)
└── client1              # Direktori Frontend Client
    └── app.py           # Menjalankan Web Interface (Port 5001)
```

## Rangkuman API Endpoints

Aplikasi `apix` mengekspos beberapa endpoint berikut:

* **`/publisher`**
  * **Method:** `GET`, `POST`
  * **Deskripsi:** Mendapatkan semua penerbit atau membuat penerbit baru.

* **`/publisher/<id>`**
  * **Method:** `GET`, `PUT`, `PATCH`, `DELETE`
  * **Deskripsi:** Operasi spesifik pada satu penerbit.

* **`/author`**
  * **Method:** `GET`, `POST`
  * **Deskripsi:** Mendapatkan semua penulis atau membuat penulis baru.

* **`/author/<id>`**
  * **Method:** `GET`, `PUT`, `PATCH`, `DELETE`
  * **Deskripsi:** Operasi spesifik pada satu penulis.

* **`/book`**
  * **Method:** `GET`, `POST`
  * **Deskripsi:** Mendapatkan semua buku atau membuat buku baru.

* **`/book/<id>`**
  * **Method:** `GET`, `PUT`, `PATCH`, `DELETE`
  * **Deskripsi:** Operasi spesifik pada satu buku.

* **`/book/publisher/<id>`**
  * **Method:** `GET`
  * **Deskripsi:** Mendapatkan daftar buku berdasarkan ID penerbit.

