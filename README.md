# Indonesia Shipping Tracker API

API untuk tracking resi pengiriman dari berbagai ekspedisi di Indonesia.

## 🚀 Fitur

- Tracking resi dari 20+ ekspedisi Indonesia
- RESTful API dengan dokumentasi otomatis
- Async/await untuk performa optimal
- Rate limiting dan error handling
- CORS support untuk integrasi frontend

## 📦 Ekspedisi yang Didukung

### Ekspedisi Domestik Besar
- **JNE** (Jalur Nugraha Ekakurir)
- **J&T Express**
- **SiCepat Ekspres**
- **Ninja Xpress**
- **Pos Indonesia**
- **TIKI**
- **RPX** (Rapid Express)
- **Lion Parcel**
- **Wahana Express**
- **SAP Express**
- **Anteraja**

### Ekspedisi Reguler & Kargo
- **Pahala Express**
- **Indah Cargo**
- **Paxel**

### Marketplace & Digital Delivery
- **SPX Indonesia** (Shopee Xpress)
- **GrabExpress**
- **GoSend**
- **Lalamove**

## 🛠️ Instalasi

1. Clone repository:
```bash
git clone <repository-url>
cd api-resi
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Setup environment variables:
```bash
cp .env.example .env
# Edit .env file dengan API keys yang valid
```

4. Jalankan server:
```bash
python main.py
```

Server akan berjalan di `http://localhost:8000`

## 📖 Dokumentasi API

Setelah server berjalan, akses dokumentasi interaktif di:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🔧 Penggunaan

### 1. Mendapatkan Daftar Ekspedisi

```bash
GET /couriers
```

Response:
```json
{
  "success": true,
  "data": {
    "jne": {
      "name": "Jalur Nugraha Ekakurir (JNE)",
      "code": "jne"
    },
    "jnt": {
      "name": "J&T Express",
      "code": "jnt"
    }
  },
  "message": "Daftar ekspedisi berhasil diambil"
}
```

### 2. Tracking Resi (POST)

```bash
POST /track
Content-Type: application/json

{
  "resi": "JNE1234567890",
  "courier": "jne"
}
```

### 3. Tracking Resi (GET)

```bash
GET /track/jne/JNE1234567890
```

Response:
```json
{
  "success": true,
  "data": {
    "resi": "JNE1234567890",
    "courier": "Jalur Nugraha Ekakurir (JNE)",
    "status": "DELIVERED",
    "receiver": "John Doe",
    "origin": "Jakarta",
    "destination": "Surabaya",
    "service": "REG",
    "history": [
      {
        "date": "2024-01-15 10:30:00",
        "desc": "Paket telah diterima",
        "location": "Surabaya"
      }
    ],
    "last_update": "2024-01-15T10:30:00"
  },
  "message": "Tracking berhasil",
  "timestamp": "2024-01-15T10:30:00"
}
```

## 🔑 API Keys (Opsional)

API ini dapat berjalan tanpa API key eksternal. Untuk fitur premium, Anda dapat menggunakan:

1. **BinderByte** (Opsional - untuk data real): https://binderbyte.com
   - Daftar akun gratis
   - Dapatkan API key
   - Masukkan ke file `.env`

**Catatan**: Tanpa API key, sistem akan menggunakan data simulasi untuk demo.

## ⚙️ Konfigurasi

Edit file `.env` untuk konfigurasi:

```env
# Server
HOST=0.0.0.0
PORT=8000
DEBUG=False

# API Keys (Opsional)
# BINDERBYTE_API_KEY=your_api_key_here

# Rate Limiting
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_WINDOW=3600
```

## 🚦 Rate Limiting

- Default: 100 requests per jam per IP
- Dapat dikonfigurasi via environment variables
- Header response menunjukkan limit yang tersisa

## 🔒 Error Handling

API mengembalikan error dalam format standar:

```json
{
  "detail": "Ekspedisi 'xyz' tidak didukung"
}
```

Status codes:
- `200`: Success
- `400`: Bad Request (parameter tidak valid)
- `404`: Not Found
- `429`: Too Many Requests (rate limit exceeded)
- `500`: Internal Server Error

## 🧪 Testing

Jalankan test dengan curl:

```bash
# Test endpoint utama
curl http://localhost:8000/

# Test daftar ekspedisi
curl http://localhost:8000/couriers

# Test tracking
curl -X POST http://localhost:8000/track \
  -H "Content-Type: application/json" \
  -d '{"resi":"TEST123","courier":"jne"}'
```

## 📝 Pengembangan

### Menambah Ekspedisi Baru

1. Edit `services/tracking_service.py`
2. Tambahkan konfigurasi ekspedisi di `self.couriers`
3. Implementasikan method tracking jika diperlukan

### Struktur Project

```
api-resi/
├── main.py              # Entry point aplikasi
├── config.py            # Konfigurasi aplikasi
├── requirements.txt     # Dependencies
├── .env.example        # Contoh environment variables
├── services/
│   ├── __init__.py
│   └── tracking_service.py  # Service untuk tracking
└── README.md           # Dokumentasi
```

## 🤝 Kontribusi

1. Fork repository
2. Buat branch fitur (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📄 Lisensi

Distributed under the MIT License. See `LICENSE` for more information.

## 📞 Support

Jika ada pertanyaan atau masalah, silakan buat issue di repository ini.