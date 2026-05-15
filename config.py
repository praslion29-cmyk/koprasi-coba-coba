# Koperasi Application Configuration

## Development Settings
DEBUG = True
TESTING = False
SQLALCHEMY_ECHO = True

## Production Settings
# DEBUG = False
# TESTING = False
# SQLALCHEMY_ECHO = False

## Database
SQLALCHEMY_DATABASE_URI = 'sqlite:///koperasi.db'
SQLALCHEMY_TRACK_MODIFICATIONS = False

## Security
SECRET_KEY = 'koperasi-simpan-pinjam-secret-key-change-in-production'
SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'

## Server
HOST = '0.0.0.0'
PORT = 5000

## Default Values
DEFAULT_BUNGA_PINJAMAN = 2.0  # Persentase bunga pinjaman
DEFAULT_LAMA_BULAN_PINJAMAN = 12
DEFAULT_BUNGA_TABUNGAN = 1.5  # Persentase bunga tabungan
