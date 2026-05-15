# Sistem Manajemen Koperasi Simpan Pinjam

Aplikasi web lengkap untuk mengelola operasional koperasi simpan pinjam dengan fitur dashboard, manajemen member, dan laporan keuangan terperinci.

## 🎯 Fitur Utama

### 1. Dashboard
- Ringkasan keuangan koperasi
- Grafik perbandingan tabungan vs pinjaman
- Distribusi saldo member
- Transaksi terbaru
- Real-time metrics

### 2. Manajemen Member
- Tambah/edit/hapus member
- Input data identitas member
- Riwayat tabungan dan pinjaman per member
- Status member
- Export data member

### 3. Manajemen Tabungan
- Pencatatan setoran tabungan
- Perhitungan bunga otomatis
- Tracking saldo tabungan
- Riwayat transaksi

### 4. Manajemen Pinjaman
- Pengajuan dan pencairan pinjaman
- Tracking cicilan
- Perhitungan bunga pinjaman
- LTV (Loan-to-Value) ratio
- Status pinjaman (aktif/lunas)

### 5. Laporan Keuangan
- **Laporan Laba Rugi**: Pendapatan, beban, laba bersih
- **Neraca**: Aset, kewajiban, ekuitas
- **Laporan Arus Kas**: Arus kas operasional, investasi, pendanaan
- **Analisis Rasio**: Current ratio, ROA, ROE, Asset utilization
- **Cetak & Export**: Laporan dalam format printable

## 📋 Teknologi yang Digunakan

### Backend
- **Python 3.8+**
- **Flask**: Web framework
- **Flask-SQLAlchemy**: ORM dan database management
- **SQLite**: Database

### Frontend
- **HTML5**: Struktur halaman
- **CSS3**: Styling dan responsive design
- **JavaScript (Vanilla)**: Interaktivitas
- **Chart.js**: Visualisasi data/grafik
- **Font Awesome**: Icon library

## 🚀 Cara Instalasi

### Prasyarat
- Python 3.8 atau lebih tinggi
- pip (Python package manager)
- Git (opsional)

### Langkah Instalasi

1. **Clone atau download repository**
   ```bash
   git clone <url-repository>
   cd koperasi_app
   ```

2. **Buat virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan aplikasi**
   ```bash
   python app.py
   ```

5. **Buka browser dan akses**
   ```
   http://localhost:5000
   ```

## 📁 Struktur Folder

```
koperasi_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── koperasi.db           # SQLite database (auto-created)
├── templates/            # HTML templates
│   ├── base.html         # Base layout template
│   ├── index.html        # Home page
│   ├── dashboard.html    # Dashboard page
│   ├── member.html       # Member management
│   └── laporan.html      # Financial reports
└── static/               # Static files
    ├── css/             # Stylesheet (optional)
    └── js/              # JavaScript files (optional)
```

## 🔌 API Endpoints

### Member API
- `GET /api/member` - Get semua member
- `POST /api/member` - Tambah member baru
- `GET /api/member/<id>` - Get detail member
- `PUT /api/member/<id>` - Update member
- `DELETE /api/member/<id>` - Hapus member

### Tabungan API
- `POST /api/tabungan/<member_id>/setoran` - Setoran tabungan
- `POST /api/tabungan/<member_id>/hitung-bunga` - Hitung bunga

### Pinjaman API
- `POST /api/pinjaman` - Buat pinjaman baru
- `POST /api/pinjaman/<id>/cicil` - Cicil pinjaman
- `GET /api/pinjaman` - Get semua pinjaman

### Laporan API
- `GET /api/laporan/dashboard` - Dashboard metrics
- `GET /api/laporan/laba-rugi` - Laporan laba rugi
- `GET /api/laporan/transaksi` - Get transaksi terbaru
- `GET /api/laporan/member-detail` - Detail per member

## 💡 Cara Penggunaan

### Menambah Member Baru
1. Klik menu "Data Member"
2. Klik tombol "Tambah Member Baru"
3. Isi form dengan data lengkap
4. Klik "Simpan"

### Mencatat Setoran Tabungan
1. Buka menu "Dashboard"
2. Klik "Detail" pada member
3. Input jumlah setoran
4. Sistem akan otomatis menambah saldo

### Membuat Pinjaman
1. Klik menu "Data Member"
2. Pilih member dari daftar
3. Klik tombol "Beri Pinjaman"
4. Isi jumlah, bunga, dan jangka waktu
5. Klik "Setujui"

### Melihat Laporan Keuangan
1. Klik menu "Laporan Keuangan"
2. Pilih jenis laporan:
   - Laporan Laba Rugi
   - Neraca
   - Arus Kas
   - Analisis Rasio
3. Klik "Cetak" untuk print

## 🗄️ Database Structure

### Tabel Member
```sql
id (PK)
nama
nomoridentitas (UNIQUE)
telepon
alamat
tanggal_bergabung
status
```

### Tabel Tabungan
```sql
id (PK)
member_id (FK)
saldo
bunga_akrual
tanggal_buka
```

### Tabel Pinjaman
```sql
id (PK)
member_id (FK)
jumlah
sisa_cicilan
bunga_persen
lama_bulan
tanggal_pengajuan
tanggal_pencairan
status
```

### Tabel Transaksi
```sql
id (PK)
member_id (FK)
tipe (setoran/penarikan/cicilan/bunga)
jumlah
deskripsi
tanggal
```

## 🎨 Customization

### Mengubah Warna
Edit file `base.html` section `<style>`:
```css
.sidebar {
    background: white; /* Ubah warna sidebar */
}

body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); /* Ubah gradient */
}
```

### Menambah Menu
Edit sidebar di `base.html`:
```html
<li class="nav-item">
    <a href="/menu-baru" class="nav-link" data-page="menu-baru">
        <span class="nav-icon"><i class="fas fa-icon"></i></span>
        <span>Menu Baru</span>
    </a>
</li>
```

### Menambah Field di Form
Edit `member.html` untuk menambah field baru:
```html
<div class="form-group">
    <label for="field-baru">Label Field Baru</label>
    <input type="text" id="field-baru">
</div>
```

## 🔒 Security Notes

1. **Jalankan dengan HTTPS** di production
2. **Set SECRET_KEY yang kuat** di app.py
3. **Gunakan environment variables** untuk sensitive data
4. **Implement authentication/login** untuk production
5. **Backup database** secara regular

## 📊 Sample Data

Aplikasi sudah dilengkapi dengan sample data untuk testing:
- 3 member contoh (Budi Santoso, Siti Nurhaliza, Ahmad Rizki)
- Masing-masing sudah memiliki tabungan dan pinjaman

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'flask'"
**Solusi:** Jalankan `pip install -r requirements.txt`

### Database Error
**Solusi:** Hapus file `koperasi.db` dan jalankan ulang app.py

### Port Already in Use
**Solusi:** Edit port di app.py `app.run(port=5001)`

### CORS Error
**Solusi:** Aplikasi ini single-domain, CORS tidak diperlukan

## 📞 Support

Untuk pertanyaan atau bug report, silakan hubungi developer.

## 📄 Lisensi

MIT License - Bebas digunakan untuk keperluan apapun

## 🎓 Dokumentasi API Lengkap

### Request Member
```bash
curl -X POST http://localhost:5000/api/member \
  -H "Content-Type: application/json" \
  -d '{
    "nama": "Budi Santoso",
    "nomoridentitas": "3271051234567890",
    "telepon": "081234567890",
    "alamat": "Jl. Merdeka No. 10"
  }'
```

### Request Setoran
```bash
curl -X POST http://localhost:5000/api/tabungan/1/setoran \
  -H "Content-Type: application/json" \
  -d '{"jumlah": 1000000}'
```

### Request Pinjaman
```bash
curl -X POST http://localhost:5000/api/pinjaman \
  -H "Content-Type: application/json" \
  -d '{
    "member_id": 1,
    "jumlah": 5000000,
    "bunga_persen": 2.0,
    "lama_bulan": 12
  }'
```

## 🚀 Deployment Guide

### Heroku
1. Buat `Procfile`: `web: python app.py`
2. `git push heroku main`

### Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

## 📝 Changelog

### v1.0.0 (Initial Release)
- Dashboard dengan metrics dan chart
- Manajemen member (CRUD)
- Manajemen tabungan dan pinjaman
- Laporan keuangan lengkap
- API endpoints
- Responsive design

---

**Happy Coding! 🎉**
