# PANDUAN LENGKAP INSTALASI & DEPLOYMENT
# Sistem Manajemen Koperasi Simpan Pinjam

## ⚡ QUICK START (5 MENIT)

### Windows:
```
1. Buka command prompt di folder koperasi_app
2. Double-click setup.bat
3. Tunggu sampai selesai
4. Buka http://localhost:5000
```

### macOS/Linux:
```bash
1. cd koperasi_app
2. chmod +x setup.sh
3. ./setup.sh
4. Buka http://localhost:5000
```

---

## 📋 INSTALASI MANUAL STEP-BY-STEP

### Langkah 1: Install Python
- Download dari https://www.python.org/downloads/
- Pilih Python 3.8 atau lebih tinggi
- **PENTING: Check "Add Python to PATH"**

### Langkah 2: Persiapan Folder
```bash
# Buka terminal/command prompt
# Navigasi ke folder aplikasi
cd path/to/koperasi_app
```

### Langkah 3: Buat Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

Anda akan melihat `(venv)` di awal baris terminal, berarti virtual env aktif.

### Langkah 4: Install Dependencies
```bash
pip install -r requirements.txt
```

### Langkah 5: Jalankan Aplikasi
```bash
python app.py
```

Output yang benar:
```
WARNING: This is a development server. Do not use it in production.
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Langkah 6: Buka Browser
```
http://localhost:5000
```

---

## 🗂️ FILE STRUCTURE PENJELASAN

```
koperasi_app/
│
├── app.py                    # ⭐ MAIN FILE - Flask application
│   └── Berisi: Models, Routes, API endpoints, Database init
│
├── config.py                 # Konfigurasi aplikasi
│
├── requirements.txt          # List library Python yang diperlukan
│
├── koperasi.db              # Database SQLite (auto-generated)
│
├── README.md                # Dokumentasi aplikasi
│
├── setup.sh                 # Setup script untuk Linux/Mac
├── setup.bat                # Setup script untuk Windows
│
└── templates/               # Folder HTML templates
    ├── base.html            # Layout utama (sidebar, header)
    ├── index.html           # Home page
    ├── dashboard.html       # Dashboard dengan metrics & chart
    ├── member.html          # Manajemen data member
    └── laporan.html         # Laporan keuangan & analisis
```

---

## 🗄️ DATABASE STRUCTURE

Aplikasi menggunakan SQLite yang otomatis dibuat. Tabel-tabel:

### Tabel `member`
| Field | Type | Deskripsi |
|-------|------|-----------|
| id | INTEGER PK | ID unik member |
| nama | STRING | Nama lengkap |
| nomoridentitas | STRING UNIQUE | KTP/SIM |
| telepon | STRING | Nomor HP |
| alamat | TEXT | Alamat |
| tanggal_bergabung | DATETIME | Waktu join |
| status | STRING | aktif/nonaktif |

### Tabel `tabungan`
| Field | Type | Deskripsi |
|-------|------|-----------|
| id | INTEGER PK | ID tabungan |
| member_id | INTEGER FK | Link ke member |
| saldo | FLOAT | Jumlah tabungan |
| bunga_akrual | FLOAT | Bunga yang terkumpul |
| tanggal_buka | DATETIME | Kapan dibuka |

### Tabel `pinjaman`
| Field | Type | Deskripsi |
|-------|------|-----------|
| id | INTEGER PK | ID pinjaman |
| member_id | INTEGER FK | Link ke member |
| jumlah | FLOAT | Total pinjaman |
| sisa_cicilan | FLOAT | Sisa yang belum dibayar |
| bunga_persen | FLOAT | % bunga per tahun |
| lama_bulan | INTEGER | Durasi cicilan |
| tanggal_pencairan | DATETIME | Tanggal cair |
| status | STRING | aktif/lunas |

### Tabel `transaksi`
| Field | Type | Deskripsi |
|-------|------|-----------|
| id | INTEGER PK | ID transaksi |
| member_id | INTEGER FK | Link ke member |
| tipe | STRING | setoran/cicilan/bunga |
| jumlah | FLOAT | Nominal |
| tanggal | DATETIME | Waktu transaksi |

---

## 🌐 DEPLOYMENT KE CLOUD

### Option 1: HEROKU (Gratis untuk testing)

1. **Install Heroku CLI**
   - Download dari https://devcenter.heroku.com/articles/heroku-cli
   - Install dan login: `heroku login`

2. **Prepare aplikasi**
   ```bash
   # Buat Procfile
   echo "web: python app.py" > Procfile
   
   # Create runtime.txt
   echo "python-3.9.13" > runtime.txt
   ```

3. **Deploy**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   heroku create nama-app-anda
   git push heroku main
   ```

4. **Database akan otomatis dibuat di cloud**
   ```bash
   heroku logs --tail  # Lihat logs
   ```

### Option 2: RAILWAY.APP (Mudah & Gratis trial)

1. **Push ke GitHub dulu**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Buka https://railway.app**
   - Login dengan GitHub
   - Connect repository
   - Deploy secara otomatis

### Option 3: REPLIT (Gratis & Instant)

1. **Buka https://replit.com**
2. **Click "Create" → "Import from GitHub"**
3. **Paste GitHub repo URL**
4. **Klik "Run" - instant live!**

### Option 4: DOCKER (Professional)

1. **Buat Dockerfile**
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   EXPOSE 5000
   CMD ["python", "app.py"]
   ```

2. **Build image**
   ```bash
   docker build -t koperasi-app .
   docker run -p 5000:5000 koperasi-app
   ```

---

## 🔌 API TESTING DENGAN POSTMAN

### Langkah Setup:
1. Download Postman: https://www.postman.com/downloads/
2. Import collection

### Test Endpoint:

**POST - Tambah Member**
```
URL: http://localhost:5000/api/member
METHOD: POST
BODY (JSON):
{
  "nama": "Joko Widodo",
  "nomoridentitas": "3271051234567890",
  "telepon": "081234567890",
  "alamat": "Jl. Gatot Subroto No. 50, Jakarta"
}
```

**GET - List Member**
```
URL: http://localhost:5000/api/member
METHOD: GET
```

**POST - Setoran Tabungan**
```
URL: http://localhost:5000/api/tabungan/1/setoran
METHOD: POST
BODY (JSON):
{
  "jumlah": 1000000
}
```

**POST - Buat Pinjaman**
```
URL: http://localhost:5000/api/pinjaman
METHOD: POST
BODY (JSON):
{
  "member_id": 1,
  "jumlah": 5000000,
  "bunga_persen": 2.0,
  "lama_bulan": 12
}
```

---

## 🚀 MENJALANKAN DI BACKGROUND (Production)

### Windows - dengan NSSM:
```batch
# Download NSSM dari: https://nssm.cc/download
nssm install KoperasiApp python app.py
nssm start KoperasiApp
```

### Linux - dengan systemd:
```bash
# Buat file /etc/systemd/system/koperasi.service
[Unit]
Description=Koperasi App
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/koperasi_app
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/python app.py

[Install]
WantedBy=multi-user.target

# Enable dan start
sudo systemctl enable koperasi.service
sudo systemctl start koperasi.service
```

### macOS - dengan LaunchAgent:
```bash
# Buat ~/Library/LaunchAgents/com.koperasi.app.plist
# dan setup startup otomatis
```

---

## 🔒 SECURITY CHECKLIST PRODUCTION

- [ ] Ubah SECRET_KEY di app.py dengan string random yang panjang
- [ ] Set DEBUG = False di config.py
- [ ] Gunakan HTTPS (SSL certificate)
- [ ] Setup database authentication
- [ ] Implement login/authentication untuk users
- [ ] Add rate limiting untuk API endpoints
- [ ] Backup database secara regular
- [ ] Monitor logs untuk suspicious activity
- [ ] Update Flask dan dependencies secara regular

---

## 🆘 TROUBLESHOOTING

### ❌ Error: "python: command not found"
**Solusi:**
- Python tidak ter-install atau tidak di PATH
- Download dari https://www.python.org/downloads/
- Saat install, **centang "Add Python to PATH"**
- Restart terminal/cmd

### ❌ Error: "No module named 'flask'"
**Solusi:**
```bash
# Pastikan virtual env aktif (harus ada (venv) di awal baris)
pip install -r requirements.txt
```

### ❌ Error: "Port 5000 already in use"
**Solusi:**
- Port 5000 sedang digunakan aplikasi lain
- Edit app.py, line terakhir:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)  # Ubah 5001
  ```

### ❌ Error: "database is locked"
**Solusi:**
```bash
# Hapus database lama
rm koperasi.db
# Jalankan ulang, database baru akan dibuat
```

### ❌ Dashboard tidak load data
**Solusi:**
- Buka Browser DevTools (F12)
- Check Console untuk error messages
- Pastikan API running (check terminal)
- Refresh halaman dengan Ctrl+Shift+R

---

## 📱 AKSES DARI DEVICE LAIN

Aplikasi berjalan di localhost (hanya device lokal bisa akses).

Untuk akses dari device lain (smartphone, PC lain):

1. **Cari IP address komputer**
   - Windows: `ipconfig` → cari "IPv4 Address"
   - Linux/Mac: `ifconfig` → cari inet

2. **Buka di device lain**
   ```
   http://[IP-ADDRESS]:5000
   Contoh: http://192.168.1.10:5000
   ```

---

## 📊 MONITORING & MAINTENANCE

### Backup Database:
```bash
# Windows
copy koperasi.db koperasi_backup_2024.db

# Linux/Mac
cp koperasi.db koperasi_backup_2024.db
```

### Monitor Log:
```bash
# Lihat log aplikasi (check terminal tempat app.py jalan)
# Error akan langsung terlihat
```

### Update Dependencies:
```bash
pip install --upgrade -r requirements.txt
```

---

## 💡 TIPS & TRICKS

1. **Test API dengan cURL:**
   ```bash
   curl -X GET http://localhost:5000/api/member
   ```

2. **Export data ke Excel:**
   - Implementasi dengan library `openpyxl` atau `pandas`

3. **Scheduling (automated tasks):**
   - Gunakan `APScheduler` untuk hitung bunga otomatis setiap bulan

4. **Add Email Notification:**
   - Gunakan `Flask-Mail` untuk notifikasi laporan

5. **Mobile App:**
   - Buat flutter/react native app yang consume API ini

---

## 📚 RESOURCES BERGUNA

- Flask Documentation: https://flask.palletsprojects.com/
- SQLAlchemy: https://www.sqlalchemy.org/
- Chart.js: https://www.chartjs.org/
- Font Awesome Icons: https://fontawesome.com/
- Python Virtual Env: https://docs.python.org/3/tutorial/venv.html

---

## 👨‍💻 DEVELOPMENT TIPS

### Add New Feature:
1. Update model di `app.py`
2. Create new API endpoint
3. Create HTML template di `templates/`
4. Add JavaScript untuk interact dengan API

### Database Migration:
```bash
# Jika schema berubah, hapus koperasi.db dan restart
# (WARNING: Data akan hilang!)
```

### Debug Mode:
- Aplikasi sudah jalan dengan DEBUG=True
- Lihat error langsung di browser
- Auto-reload saat file berubah

---

**Good luck! 🎉 Semoga aplikasi ini bermanfaat untuk koperasi Anda!**
