# 📮 Postman Collection Guide

Panduan lengkap untuk menggunakan Postman Collection untuk testing Indonesia Shipping Tracker API.

## 📁 Files yang Tersedia

1. **Indonesia_Shipping_Tracker_API.postman_collection.json** - Collection utama
2. **Indonesia_Shipping_Tracker_Environment.postman_environment.json** - Environment variables

## 🚀 Cara Import ke Postman

### 1. Import Collection
1. Buka Postman
2. Klik **Import** (tombol di kiri atas)
3. Drag & drop file `Indonesia_Shipping_Tracker_API.postman_collection.json`
4. Klik **Import**

### 2. Import Environment
1. Klik **Import** lagi
2. Drag & drop file `Indonesia_Shipping_Tracker_Environment.postman_environment.json`
3. Klik **Import**
4. Pilih environment "Indonesia Shipping Tracker - Local" di dropdown kanan atas

## 🔧 Environment Variables

| Variable | Default Value | Description |
|----------|---------------|-------------|
| `base_url` | `http://localhost:8000` | Base URL API server |
| `resi_number` | `TEST1234567890` | Nomor resi untuk testing |
| `courier_code` | `jne` | Kode ekspedisi untuk testing |

## 📋 Available Requests

### 1. **API Info** (GET /)
- Mendapatkan informasi dasar API
- Method: GET
- URL: `{{base_url}}/`

### 2. **Get All Couriers** (GET /couriers)
- Mendapatkan daftar semua ekspedisi yang didukung
- Method: GET
- URL: `{{base_url}}/couriers`

### 3. **Track Package (POST)** (POST /track)
- Tracking resi via POST method
- Method: POST
- URL: `{{base_url}}/track`
- Body: JSON dengan `resi` dan `courier`

### 4. **Track Package (GET)** (GET /track/{courier}/{resi})
- Tracking resi via GET method
- Method: GET
- URL: `{{base_url}}/track/{{courier_code}}/{{resi_number}}`

### 5. **Specific Courier Tests**
- **Track JNE Package** - Test khusus untuk JNE
- **Track J&T Package** - Test khusus untuk J&T Express
- **Track SiCepat Package** - Test khusus untuk SiCepat
- **Track Ninja Express Package** - Test khusus untuk Ninja Express
- **Track Pos Indonesia Package** - Test khusus untuk Pos Indonesia
- **Track SPX Package** - Test khusus untuk SPX (Shopee Express)

### 6. **Error Testing**
- **Test Invalid Courier** - Test dengan ekspedisi yang tidak valid
- **Test Missing Parameters** - Test dengan parameter yang tidak lengkap

## 🧪 Cara Testing

### 1. Jalankan Server
```bash
# Pastikan server berjalan
python3 simple_server.py
# atau
python main.py
```

### 2. Test Individual Request
1. Pilih request yang ingin ditest
2. Klik **Send**
3. Lihat response di bagian bawah

### 3. Run Collection
1. Klik kanan pada collection name
2. Pilih **Run collection**
3. Klik **Run Indonesia Shipping Tracker API**
4. Lihat hasil test semua endpoint

## 📊 Expected Responses

### Success Response (200)
```json
{
  "success": true,
  "data": {
    "resi": "TEST1234567890",
    "courier": "Jalur Nugraha Ekakurir (JNE)",
    "status": "Dalam Perjalanan",
    "receiver": "Penerima",
    "origin": "Jakarta",
    "destination": "Surabaya",
    "service": "Regular",
    "history": [...],
    "last_update": "2024-01-15T10:30:00",
    "note": "Data simulasi - untuk demo"
  },
  "message": "Tracking berhasil",
  "timestamp": "2024-01-15T10:30:00"
}
```

### Error Response (400/404/500)
```json
{
  "detail": "Ekspedisi 'invalid_courier' tidak didukung"
}
```

## 🔄 Customization

### Mengubah Environment Variables
1. Klik gear icon (⚙️) di kanan atas
2. Pilih environment yang aktif
3. Edit nilai variables sesuai kebutuhan
4. Klik **Update**

### Menambah Request Baru
1. Klik kanan pada collection
2. Pilih **Add request**
3. Konfigurasi method, URL, headers, dan body
4. Save request

## 🚨 Troubleshooting

### Server Connection Error
- Pastikan server berjalan di `http://localhost:8000`
- Check environment variable `base_url`

### Invalid Response
- Pastikan format JSON request benar
- Check required parameters (`resi` dan `courier`)

### Courier Not Supported
- Lihat daftar courier yang didukung via `/couriers` endpoint
- Gunakan kode courier yang valid (jne, jnt, sicepat, dll)

## 📝 Tips

1. **Gunakan Variables** - Manfaatkan environment variables untuk mudah switch antar environment
2. **Save Responses** - Save response yang berguna sebagai example
3. **Add Tests** - Tambahkan test scripts untuk validasi otomatis
4. **Documentation** - Tambahkan deskripsi pada setiap request untuk tim

## 🔗 Quick Links

- **API Documentation**: http://localhost:8000/docs (jika menggunakan FastAPI)
- **Collection Runner**: Untuk run semua tests sekaligus
- **Environment Manager**: Untuk manage multiple environments (local, staging, production)