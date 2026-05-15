from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import os
import json
from sqlalchemy import func

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///koperasi.db'
app.config['SECRET_KEY'] = 'koperasi-simpan-pinjam-secret-key'

db = SQLAlchemy(app)

# ==================== MODELS ====================

class Member(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    nomoridentitas = db.Column(db.String(50), unique=True, nullable=False)
    telepon = db.Column(db.String(20))
    alamat = db.Column(db.Text)
    tanggal_bergabung = db.Column(db.DateTime, default=datetime.now)
    status = db.Column(db.String(20), default='aktif')
    
    tabungan = db.relationship('Tabungan', backref='member', lazy=True, cascade='all, delete-orphan')
    pinjaman = db.relationship('Pinjaman', backref='member', lazy=True, cascade='all, delete-orphan')
    transaksi = db.relationship('Transaksi', backref='member', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'nama': self.nama,
            'nomoridentitas': self.nomoridentitas,
            'telepon': self.telepon,
            'alamat': self.alamat,
            'tanggal_bergabung': self.tanggal_bergabung.strftime('%Y-%m-%d'),
            'status': self.status
        }

class Tabungan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), nullable=False)
    saldo = db.Column(db.Float, default=0)
    bunga_akrual = db.Column(db.Float, default=0)
    tanggal_buka = db.Column(db.DateTime, default=datetime.now)
    
    def to_dict(self):
        return {
            'id': self.id,
            'member_id': self.member_id,
            'saldo': self.saldo,
            'bunga_akrual': self.bunga_akrual,
            'total': self.saldo + self.bunga_akrual,
            'tanggal_buka': self.tanggal_buka.strftime('%Y-%m-%d')
        }

class Pinjaman(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), nullable=False)
    jumlah = db.Column(db.Float, nullable=False)
    sisa_cicilan = db.Column(db.Float, nullable=False)
    bunga_persen = db.Column(db.Float, default=2.0)
    lama_bulan = db.Column(db.Integer)
    tanggal_pengajuan = db.Column(db.DateTime, default=datetime.now)
    tanggal_pencairan = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='aktif')
    
    def to_dict(self):
        return {
            'id': self.id,
            'member_id': self.member_id,
            'jumlah': self.jumlah,
            'sisa_cicilan': self.sisa_cicilan,
            'bunga_persen': self.bunga_persen,
            'lama_bulan': self.lama_bulan,
            'tanggal_pengajuan': self.tanggal_pengajuan.strftime('%Y-%m-%d'),
            'status': self.status,
            'ltv': round((self.sisa_cicilan / (self.member.tabungan[0].saldo + 1)) * 100, 2) if self.member.tabungan else 0
        }

class Transaksi(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    member_id = db.Column(db.Integer, db.ForeignKey('member.id'), nullable=False)
    tipe = db.Column(db.String(50), nullable=False)  # 'setoran', 'penarikan', 'cicilan', 'bunga'
    jumlah = db.Column(db.Float, nullable=False)
    deskripsi = db.Column(db.Text)
    tanggal = db.Column(db.DateTime, default=datetime.now)
    
    def to_dict(self):
        return {
            'id': self.id,
            'member_id': self.member_id,
            'tipe': self.tipe,
            'jumlah': self.jumlah,
            'deskripsi': self.deskripsi,
            'tanggal': self.tanggal.strftime('%Y-%m-%d %H:%M:%S')
        }

# ==================== ROUTES ====================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/member')
def member_page():
    return render_template('member.html')

@app.route('/laporan')
def laporan_page():
    return render_template('laporan.html')

# ==================== API ENDPOINTS ====================

# MEMBER API
@app.route('/api/member', methods=['GET'])
def get_members():
    members = Member.query.all()
    return jsonify([m.to_dict() for m in members])

@app.route('/api/member', methods=['POST'])
def create_member():
    data = request.json
    try:
        member = Member(
            nama=data['nama'],
            nomoridentitas=data['nomoridentitas'],
            telepon=data.get('telepon'),
            alamat=data.get('alamat')
        )
        tabungan = Tabungan(member=member)
        db.session.add(member)
        db.session.add(tabungan)
        db.session.commit()
        return jsonify({'success': True, 'id': member.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/member/<int:id>', methods=['GET'])
def get_member(id):
    member = Member.query.get_or_404(id)
    data = member.to_dict()
    data['tabungan'] = [t.to_dict() for t in member.tabungan]
    data['pinjaman'] = [p.to_dict() for p in member.pinjaman]
    return jsonify(data)

@app.route('/api/member/<int:id>', methods=['PUT'])
def update_member(id):
    member = Member.query.get_or_404(id)
    data = request.json
    member.nama = data.get('nama', member.nama)
    member.telepon = data.get('telepon', member.telepon)
    member.alamat = data.get('alamat', member.alamat)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/api/member/<int:id>', methods=['DELETE'])
def delete_member(id):
    member = Member.query.get_or_404(id)
    db.session.delete(member)
    db.session.commit()
    return jsonify({'success': True})

# TABUNGAN API
@app.route('/api/tabungan/<int:member_id>/setoran', methods=['POST'])
def setoran_tabungan(member_id):
    data = request.json
    member = Member.query.get_or_404(member_id)
    tabungan = member.tabungan[0] if member.tabungan else None
    
    if not tabungan:
        return jsonify({'success': False, 'error': 'Tabungan tidak ditemukan'}), 400
    
    tabungan.saldo += data['jumlah']
    transaksi = Transaksi(
        member_id=member_id,
        tipe='setoran',
        jumlah=data['jumlah'],
        deskripsi='Setoran tabungan'
    )
    db.session.add(transaksi)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/api/tabungan/<int:member_id>/hitung-bunga', methods=['POST'])
def hitung_bunga(member_id):
    data = request.json
    member = Member.query.get_or_404(member_id)
    tabungan = member.tabungan[0] if member.tabungan else None
    
    if not tabungan:
        return jsonify({'success': False, 'error': 'Tabungan tidak ditemukan'}), 400
    
    bunga = tabungan.saldo * (data['bunga_persen'] / 100 / 12)  # Bunga per bulan
    tabungan.bunga_akrual += bunga
    transaksi = Transaksi(
        member_id=member_id,
        tipe='bunga',
        jumlah=bunga,
        deskripsi='Bunga tabungan'
    )
    db.session.add(transaksi)
    db.session.commit()
    return jsonify({'success': True, 'bunga': bunga})

# PINJAMAN API
@app.route('/api/pinjaman', methods=['POST'])
def create_pinjaman():
    data = request.json
    member = Member.query.get_or_404(data['member_id'])
    
    pinjaman = Pinjaman(
        member_id=data['member_id'],
        jumlah=data['jumlah'],
        sisa_cicilan=data['jumlah'],
        bunga_persen=data.get('bunga_persen', 2.0),
        lama_bulan=data.get('lama_bulan', 12),
        tanggal_pencairan=datetime.now()
    )
    transaksi = Transaksi(
        member_id=data['member_id'],
        tipe='cicilan',
        jumlah=data['jumlah'],
        deskripsi='Pencairan pinjaman'
    )
    db.session.add(pinjaman)
    db.session.add(transaksi)
    db.session.commit()
    return jsonify({'success': True, 'id': pinjaman.id}), 201

@app.route('/api/pinjaman/<int:id>/cicil', methods=['POST'])
def cicil_pinjaman(id):
    data = request.json
    pinjaman = Pinjaman.query.get_or_404(id)
    
    if pinjaman.sisa_cicilan <= 0:
        return jsonify({'success': False, 'error': 'Pinjaman sudah lunas'}), 400
    
    pinjaman.sisa_cicilan -= data['jumlah']
    if pinjaman.sisa_cicilan <= 0:
        pinjaman.status = 'lunas'
    
    transaksi = Transaksi(
        member_id=pinjaman.member_id,
        tipe='cicilan',
        jumlah=data['jumlah'],
        deskripsi='Cicilan pinjaman'
    )
    db.session.add(transaksi)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/api/pinjaman', methods=['GET'])
def get_pinjaman():
    pinjaman = Pinjaman.query.all()
    return jsonify([p.to_dict() for p in pinjaman])

# LAPORAN API
@app.route('/api/laporan/dashboard', methods=['GET'])
def laporan_dashboard():
    try:
        total_member = Member.query.count()
        total_tabungan = db.session.query(func.sum(Tabungan.saldo)).scalar() or 0
        total_pinjaman = db.session.query(func.sum(Pinjaman.sisa_cicilan)).scalar() or 0
        total_bunga = db.session.query(func.sum(Tabungan.bunga_akrual)).scalar() or 0
        
        return jsonify({
            'total_member': total_member,
            'total_tabungan': round(total_tabungan, 2),
            'total_pinjaman': round(total_pinjaman, 2),
            'total_bunga': round(total_bunga, 2)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/laporan/laba-rugi', methods=['GET'])
def laporan_laba_rugi():
    try:
        # Pendapatan
        bunga_pinjaman = db.session.query(func.sum(Transaksi.jumlah)).filter(
            Transaksi.tipe == 'bunga'
        ).scalar() or 0
        denda = db.session.query(func.sum(Transaksi.jumlah)).filter(
            Transaksi.tipe == 'denda'
        ).scalar() or 0
        
        # Beban (simplified)
        beban_operasional = total_tabungan * 0.02  # 2% dari total tabungan
        beban_gaji = 20000000  # Fixed amount
        beban_bunga = total_tabungan * 0.015  # 1.5% interest to savers
        
        total_pendapatan = bunga_pinjaman + denda
        total_beban = beban_operasional + beban_gaji + beban_bunga
        laba_bersih = total_pendapatan - total_beban
        
        return jsonify({
            'pendapatan': {
                'bunga_pinjaman': round(bunga_pinjaman, 2),
                'denda': round(denda, 2),
                'total': round(total_pendapatan, 2)
            },
            'beban': {
                'operasional': round(beban_operasional, 2),
                'gaji': round(beban_gaji, 2),
                'bunga_simpanan': round(beban_bunga, 2),
                'total': round(total_beban, 2)
            },
            'laba_bersih': round(laba_bersih, 2),
            'margin': round((laba_bersih / total_pendapatan * 100) if total_pendapatan > 0 else 0, 2)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/laporan/transaksi', methods=['GET'])
def laporan_transaksi():
    try:
        limit = request.args.get('limit', 20, type=int)
        transaksi = Transaksi.query.order_by(Transaksi.tanggal.desc()).limit(limit).all()
        return jsonify([t.to_dict() for t in transaksi])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/laporan/member-detail', methods=['GET'])
def laporan_member_detail():
    try:
        members = Member.query.all()
        data = []
        for member in members:
            tabungan = member.tabungan[0] if member.tabungan else None
            total_saldo = 0
            if tabungan:
                total_saldo = tabungan.saldo + tabungan.bunga_akrual
            
            data.append({
                'id': member.id,
                'nama': member.nama,
                'saldo': total_saldo,
                'pinjaman_aktif': sum([p.sisa_cicilan for p in member.pinjaman if p.status == 'aktif']),
                'bunga_akrual': tabungan.bunga_akrual if tabungan else 0
            })
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== DATABASE INIT ====================

def init_db():
    with app.app_context():
        db.create_all()
        
        # Add sample data if empty
        if Member.query.count() == 0:
            sample_members = [
                {
                    'nama': 'Budi Santoso',
                    'nomoridentitas': '3271051234567890',
                    'telepon': '081234567890',
                    'alamat': 'Jl. Merdeka No. 10, Jakarta'
                },
                {
                    'nama': 'Siti Nurhaliza',
                    'nomoridentitas': '3271051234567891',
                    'telepon': '082345678901',
                    'alamat': 'Jl. Sudirman No. 20, Jakarta'
                },
                {
                    'nama': 'Ahmad Rizki',
                    'nomoridentitas': '3271051234567892',
                    'telepon': '083456789012',
                    'alamat': 'Jl. Gatot Subroto No. 30, Jakarta'
                },
            ]
            
            for member_data in sample_members:
                member = Member(**member_data)
                tabungan = Tabungan(saldo=5000000 + len(Member.query.all()) * 1000000)
                member.tabungan.append(tabungan)
                db.session.add(member)
            
            db.session.commit()
            print("Sample data created!")

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
