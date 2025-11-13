# Indonesia Shipping Tracker API

Track shipments from 20+ Indonesian courier services with real-time status updates and delivery history.

## 🚀 Features

- **20+ Indonesian Couriers** - JNE, J&T, SiCepat, Ninja Express, Pos Indonesia, TIKI, and more
- **Real-time Tracking** - Get current shipment status and location
- **Delivery History** - Complete tracking timeline from pickup to delivery
- **RESTful API** - Simple HTTP requests with JSON responses
- **High Performance** - Fast response times with async processing
- **Error Handling** - Comprehensive error messages and status codes

## 📦 Supported Couriers

### Major Domestic Couriers
- **JNE** (Jalur Nugraha Ekakurir) - Indonesia's largest courier
- **J&T Express** - Popular e-commerce courier
- **SiCepat Ekspres** - Fast delivery service
- **Ninja Xpress** - Same-day and regular delivery
- **Pos Indonesia** - National postal service
- **TIKI** - Established courier service
- **RPX** (Rapid Express) - Express cargo service
- **Lion Parcel** - Lion Group courier service
- **Wahana Express** - Nationwide courier network
- **SAP Express** - Major national courier
- **Anteraja** - Digital-first courier service

### Regional & Cargo Services
- **Pahala Express** - Regional courier service
- **Indah Cargo** - Inter-city cargo service
- **Paxel** - App-based delivery service

### Marketplace & Digital Delivery
- **SPX Indonesia** (Shopee Xpress) - Shopee's official courier
- **GrabExpress** - Grab's delivery service
- **GoSend** - Gojek's courier service
- **Lalamove** - Last-mile delivery service

## 🔧 API Endpoints

### Get Supported Couriers
```http
GET /couriers
```

**Response:**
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
  "message": "Courier list retrieved successfully"
}
```

### Track Shipment (POST)
```http
POST /track
Content-Type: application/json

{
  "resi": "JNE1234567890",
  "courier": "jne"
}
```

### Track Shipment (GET)
```http
GET /track/{courier}/{tracking_number}
```

**Example:**
```http
GET /track/jne/JNE1234567890
```

**Response:**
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
        "desc": "Package delivered successfully",
        "location": "Surabaya"
      },
      {
        "date": "2024-01-15 08:00:00",
        "desc": "Out for delivery",
        "location": "Surabaya"
      }
    ],
    "last_update": "2024-01-15T10:30:00"
  },
  "message": "Tracking successful",
  "timestamp": "2024-01-15T10:30:00"
}
```

## 📋 Request Parameters

### POST /track
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `resi` | string | Yes | Tracking number/AWB |
| `courier` | string | Yes | Courier code (jne, jnt, sicepat, etc.) |

### GET /track/{courier}/{resi}
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `courier` | string | Yes | Courier code in URL path |
| `resi` | string | Yes | Tracking number in URL path |

## 📊 Response Format

### Success Response (200)
```json
{
  "success": true,
  "data": {
    "resi": "string",
    "courier": "string",
    "status": "string",
    "receiver": "string",
    "origin": "string",
    "destination": "string",
    "service": "string",
    "history": [
      {
        "date": "string",
        "desc": "string",
        "location": "string"
      }
    ],
    "last_update": "string"
  },
  "message": "string",
  "timestamp": "string"
}
```

### Error Response (400/404/500)
```json
{
  "detail": "Error message description"
}
```

## 🔑 Courier Codes

| Code | Courier Name |
|------|--------------|
| `jne` | JNE (Jalur Nugraha Ekakurir) |
| `jnt` | J&T Express |
| `sicepat` | SiCepat Ekspres |
| `ninja` | Ninja Xpress |
| `pos` | Pos Indonesia |
| `tiki` | TIKI |
| `rpx` | RPX (Rapid Express) |
| `lion` | Lion Parcel |
| `wahana` | Wahana Express |
| `sap` | SAP Express |
| `anteraja` | Anteraja |
| `pahala` | Pahala Express |
| `indah` | Indah Cargo |
| `paxel` | Paxel |
| `spx` | SPX Indonesia (Shopee Xpress) |
| `grab` | GrabExpress |
| `gosend` | GoSend |
| `lalamove` | Lalamove |

## 🚨 Error Codes

| HTTP Code | Description |
|-----------|-------------|
| `200` | Success |
| `400` | Bad Request - Invalid parameters |
| `404` | Not Found - Invalid endpoint |
| `429` | Too Many Requests - Rate limit exceeded |
| `500` | Internal Server Error |

## 💡 Usage Examples

### JavaScript (Fetch)
```javascript
// Track package using POST
const response = await fetch('https://api.example.com/track', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-RapidAPI-Key': 'YOUR_API_KEY',
    'X-RapidAPI-Host': 'indonesia-shipping-tracker.p.rapidapi.com'
  },
  body: JSON.stringify({
    resi: 'JNE1234567890',
    courier: 'jne'
  })
});

const data = await response.json();
console.log(data);
```

### Python (Requests)
```python
import requests

url = "https://indonesia-shipping-tracker.p.rapidapi.com/track"
payload = {
    "resi": "JNE1234567890",
    "courier": "jne"
}
headers = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": "YOUR_API_KEY",
    "X-RapidAPI-Host": "indonesia-shipping-tracker.p.rapidapi.com"
}

response = requests.post(url, json=payload, headers=headers)
print(response.json())
```

### cURL
```bash
curl -X POST \
  https://indonesia-shipping-tracker.p.rapidapi.com/track \
  -H 'Content-Type: application/json' \
  -H 'X-RapidAPI-Key: YOUR_API_KEY' \
  -H 'X-RapidAPI-Host: indonesia-shipping-tracker.p.rapidapi.com' \
  -d '{
    "resi": "JNE1234567890",
    "courier": "jne"
  }'
```

## 🎯 Use Cases

- **E-commerce Platforms** - Integrate shipment tracking into your online store
- **Logistics Management** - Monitor multiple shipments across different couriers
- **Customer Service** - Provide real-time delivery updates to customers
- **Mobile Apps** - Build tracking features in delivery apps
- **Business Intelligence** - Analyze delivery performance and patterns

## 📈 Rate Limits

- **Free Tier**: 100 requests per hour
- **Pro Tier**: 1,000 requests per hour
- **Enterprise**: Custom limits available

## 🛠️ SDKs & Libraries

- **JavaScript/Node.js**: Available
- **Python**: Available
- **PHP**: Available
- **Java**: Available

## 📞 Support

- **Documentation**: Full API documentation with examples
- **Response Time**: < 24 hours
- **Support Channels**: Email, GitHub Issues
- **Status Page**: Real-time API status monitoring

## 🔒 Security

- **HTTPS Only**: All requests must use HTTPS
- **API Key Authentication**: Secure access with RapidAPI keys
- **Rate Limiting**: Prevents abuse and ensures fair usage
- **Data Privacy**: No tracking data is stored permanently

## 🌟 Why Choose This API?

✅ **Comprehensive Coverage** - 20+ major Indonesian couriers in one API  
✅ **Real-time Data** - Live tracking information and status updates  
✅ **Developer Friendly** - Simple REST API with clear documentation  
✅ **High Reliability** - 99.9% uptime with robust error handling  
✅ **Fast Response** - Optimized for speed with async processing  
✅ **Regular Updates** - Continuously updated with new courier support