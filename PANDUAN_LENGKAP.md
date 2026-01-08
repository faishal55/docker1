# 🐳 PANDUAN LENGKAP - Aplikasi Flask Docker

## ⚠️ LANGKAH PERTAMA: Jalankan Docker Desktop

1. **Buka Docker Desktop** di Windows
2. Tunggu hingga Docker engine berjalan (icon di system tray akan berwarna hijau)
3. Pastikan tidak ada error di Docker Desktop

---

## 📝 File yang Sudah Dibuat

✅ **app.py** - Aplikasi Flask dengan UI menarik
✅ **Dockerfile** - Konfigurasi Docker
✅ **requirements.txt** - Dependencies Python
✅ **.dockerignore** - File yang diabaikan saat build
✅ **README.md** - Dokumentasi

---

## 🚀 CARA MENJALANKAN (Ikuti Berurutan)

### STEP 1: Build Docker Image

Buka terminal di VS Code atau PowerShell, kemudian jalankan:

```powershell
cd c:\laragon\www\docker1
docker build -t flask-app .
```

Output yang sukses akan menampilkan:
```
Successfully built xxxxx
Successfully tagged flask-app:latest
```

---

### STEP 2: Jalankan Container

```powershell
docker run -d -p 5000:5000 --name my-flask-app flask-app
```

Perintah ini akan:
- `-d` : Jalankan di background (detached mode)
- `-p 5000:5000` : Map port 5000 container ke port 5000 host
- `--name my-flask-app` : Beri nama container
- `flask-app` : Nama image yang akan dijalankan

---

### STEP 3: Verifikasi Container Berjalan

```powershell
docker ps
```

Anda akan melihat container `my-flask-app` dalam status "Up".

---

### STEP 4: Akses Aplikasi

Buka browser dan akses:
```
http://localhost:5000
```

Anda akan melihat halaman dengan:
- 🐳 Icon Docker
- "Halo dari Docker!"
- Waktu server yang update real-time
- Tombol untuk akses API

---

### STEP 5: Test API Endpoint

Buka di browser:
```
http://localhost:5000/api
```

Akan menampilkan JSON response:
```json
{
  "message": "Selamat! Aplikasi Flask Anda berjalan di Docker",
  "status": "success",
  "timestamp": "2026-01-08T...",
  "container": "docker-flask-app"
}
```

---

## 📸 CARA AMBIL SCREENSHOT

### Opsi 1: Screenshot Manual
1. Buka browser ke `http://localhost:5000`
2. Tekan `Windows + Shift + S` untuk Snipping Tool
3. Ambil screenshot aplikasi yang berjalan

### Opsi 2: Screenshot Docker Desktop
1. Buka Docker Desktop
2. Klik tab "Containers"
3. Lihat container `my-flask-app` yang berjalan (Status: Running)
4. Screenshot tampilan ini

### Opsi 3: Screenshot Terminal
```powershell
docker ps
docker logs my-flask-app
```
Screenshot output dari perintah di atas.

---

## 🐳 PUSH KE DOCKER HUB

### STEP 1: Buat Account Docker Hub (jika belum punya)
1. Kunjungi: https://hub.docker.com/signup
2. Daftar dengan email Anda
3. Verifikasi email
4. Catat **username** Docker Hub Anda

---

### STEP 2: Login ke Docker Hub

```powershell
docker login
```

Masukkan:
- Username: `username_dockerhub_anda`
- Password: `password_anda`

Jika sukses akan muncul: `Login Succeeded`

---

### STEP 3: Tag Image dengan Username Docker Hub

```powershell
docker tag flask-app username/flask-app:latest
```

**⚠️ PENTING**: Ganti `username` dengan username Docker Hub Anda!

Contoh jika username Anda adalah `johndoe`:
```powershell
docker tag flask-app johndoe/flask-app:latest
```

---

### STEP 4: Push Image ke Docker Hub

```powershell
docker push username/flask-app:latest
```

Ganti `username` dengan username Anda.

Proses upload akan dimulai. Tunggu hingga selesai (biasanya 1-3 menit).

---

### STEP 5: Verifikasi di Docker Hub

1. Login ke https://hub.docker.com
2. Klik "Repositories"
3. Anda akan melihat repository `flask-app`
4. Klik untuk melihat detail

Link image Anda akan berformat:
```
https://hub.docker.com/r/username/flask-app
```

---

## 🔧 PERINTAH DOCKER BERGUNA

### Lihat semua container (termasuk yang berhenti)
```powershell
docker ps -a
```

### Lihat logs container
```powershell
docker logs my-flask-app
```

### Lihat logs secara real-time
```powershell
docker logs -f my-flask-app
```

### Stop container
```powershell
docker stop my-flask-app
```

### Start container yang sudah ada
```powershell
docker start my-flask-app
```

### Restart container
```powershell
docker restart my-flask-app
```

### Hapus container (harus stop dulu)
```powershell
docker stop my-flask-app
docker rm my-flask-app
```

### Lihat semua images
```powershell
docker images
```

### Hapus image
```powershell
docker rmi flask-app
```

### Masuk ke dalam container (untuk debugging)
```powershell
docker exec -it my-flask-app /bin/bash
```

### Lihat resource usage
```powershell
docker stats my-flask-app
```

---

## 📊 STRUKTUR PROYEK

```
c:\laragon\www\docker1/
│
├── app.py                  # Aplikasi Flask utama
├── requirements.txt        # Dependencies Python
├── Dockerfile             # Konfigurasi Docker
├── .dockerignore          # File yang diabaikan saat build
├── README.md              # Dokumentasi utama
└── PANDUAN_LENGKAP.md     # File ini (panduan detail)
```

---

## 🌐 ENDPOINTS APLIKASI

| Endpoint | Method | Deskripsi |
|----------|--------|-----------|
| `/` | GET | Halaman utama dengan UI |
| `/api` | GET | API info dalam format JSON |
| `/api/time` | GET | Current server time |
| `/health` | GET | Health check endpoint |

---

## 🎨 FITUR APLIKASI

✅ **UI Modern** dengan gradient background
✅ **Real-time clock** yang update setiap detik
✅ **RESTful API** endpoints
✅ **Health check** untuk monitoring
✅ **Responsive design**
✅ **Docker optimized**

---

## ❓ TROUBLESHOOTING

### Problem: Docker daemon not running
**Solusi**: Jalankan Docker Desktop dan tunggu hingga status "running"

### Problem: Port 5000 already in use
**Solusi**: 
```powershell
# Gunakan port lain
docker run -d -p 5001:5000 --name my-flask-app flask-app
# Akses di http://localhost:5001
```

### Problem: Container exits immediately
**Solusi**: 
```powershell
# Lihat logs untuk error
docker logs my-flask-app
```

### Problem: Cannot push to Docker Hub
**Solusi**: 
1. Pastikan sudah login: `docker login`
2. Pastikan tag image dengan format `username/repository:tag`
3. Pastikan punya akses ke repository

---

## 📋 CHECKLIST TUGAS

Pastikan Anda sudah melakukan:

- [ ] Docker Desktop berjalan
- [ ] Build image berhasil
- [ ] Container berjalan (cek dengan `docker ps`)
- [ ] Aplikasi bisa diakses di browser (http://localhost:5000)
- [ ] Screenshot aplikasi berjalan
- [ ] Screenshot `docker ps` showing container running
- [ ] Login ke Docker Hub berhasil
- [ ] Image sudah di-tag dengan username Docker Hub
- [ ] Image sudah di-push ke Docker Hub
- [ ] Verifikasi image di Docker Hub web interface
- [ ] Catat link Docker Hub: `https://hub.docker.com/r/username/flask-app`

---

## 🎓 PENJELASAN DOCKERFILE

```dockerfile
FROM python:3.11-slim          # Base image: Python 3.11 versi ringan
WORKDIR /app                   # Set working directory di container
COPY requirements.txt .        # Copy file requirements ke container
RUN pip install --no-cache-dir -r requirements.txt  # Install dependencies
COPY . .                       # Copy semua file aplikasi
EXPOSE 5000                    # Expose port 5000
ENV FLASK_APP=app.py           # Set environment variable
CMD ["python", "app.py"]       # Command untuk menjalankan aplikasi
```

---

## 📚 SUMBER DAYA TAMBAHAN

- **Docker Documentation**: https://docs.docker.com/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **Docker Hub**: https://hub.docker.com/

---

## 📞 BANTUAN

Jika ada error atau pertanyaan, share:
1. Output dari `docker version`
2. Output dari `docker ps -a`
3. Output dari `docker logs my-flask-app`
4. Screenshot error yang muncul

---

**Dibuat**: 8 Januari 2026
**Aplikasi**: Flask + Docker
**Python Version**: 3.11
**Flask Version**: 3.0.0

---

## 🎯 NEXT STEPS (Opsional)

Setelah berhasil, Anda bisa:
1. Tambahkan database (PostgreSQL/MySQL)
2. Implementasi Docker Compose untuk multi-container
3. Setup CI/CD dengan GitHub Actions
4. Deploy ke cloud (AWS, GCP, Azure)
5. Tambahkan nginx sebagai reverse proxy

**SELAMAT MENCOBA! 🚀**
