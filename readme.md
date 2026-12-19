# Blockchain Sederhana dengan Flask

Migrasi program blockchain dari Python (terminal) menjadi REST API menggunakan **Flask**. Class `Blockchain` tetap sama, hanya menu `input()`/`print()` diganti menjadi endpoint.

## Cara Menjalankan

```
python -m venv venv
venv\Scripts\activate
pip install flask
python app.py
```

Server berjalan di `http://127.0.0.1:5000`.

## Daftar Endpoint

![alt text](image.png)

## Flask vs FastAPI

Flask dan FastAPI sama-sama framework untuk membuat API. Bedanya, FastAPI punya halaman `/docs` otomatis yang bisa dipakai untuk test endpoint dari browser, tanpa Postman. Flask tidak punya itu bawaan.

Jadi untuk Flask:

- Endpoint GET (`/chain`, `/validate`) bisa langsung dibuka di browser, hasilnya JSON.
- Endpoint POST (`/mine`, `/hack`, `/restore`) tidak bisa dari address bar browser, jadi perlu Postman, Insomnia, Thunder Client (extension VS Code), atau curl.

## Cara Test di Postman

Pastikan Flask sedang berjalan.

### 1. Test GET `/chain`

![alt text](image-1.png)

### 2. Test POST `/mine`

![alt text](image-2.png)

### 3. Test POST `/hack`

![alt text](image-3.png)

### 4. Test POST `/restore`

![alt text](image-4.png)
