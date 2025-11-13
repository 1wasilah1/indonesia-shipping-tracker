# 🚀 RapidAPI Postman Collection Guide

Complete guide for testing Indonesia Shipping Tracker API on RapidAPI marketplace using Postman.

## 📁 Files Included

1. **`Indonesia_Shipping_Tracker_RapidAPI.postman_collection.json`** - RapidAPI Collection
2. **`Indonesia_Shipping_Tracker_RapidAPI.postman_environment.json`** - RapidAPI Environment

## 🔧 Setup Instructions

### 1. Import Collection
1. Open Postman
2. Click **Import** button
3. Drag & drop `Indonesia_Shipping_Tracker_RapidAPI.postman_collection.json`
4. Click **Import**

### 2. Import Environment
1. Click **Import** again
2. Drag & drop `Indonesia_Shipping_Tracker_RapidAPI.postman_environment.json`
3. Click **Import**
4. Select "Indonesia Shipping Tracker - RapidAPI" environment

### 3. Configure RapidAPI Key
1. Click gear icon (⚙️) in top right
2. Select "Indonesia Shipping Tracker - RapidAPI" environment
3. Update `rapidapi_key` value with your actual RapidAPI key
4. Click **Update**

## 🔑 Environment Variables

| Variable | Value | Description |
|----------|-------|-------------|
| `base_url` | `https://indonesia-shipping-tracker.p.rapidapi.com` | RapidAPI base URL |
| `rapidapi_key` | `YOUR_RAPIDAPI_KEY_HERE` | Your RapidAPI subscription key |
| `rapidapi_host` | `indonesia-shipping-tracker.p.rapidapi.com` | RapidAPI host header |
| `tracking_number` | `TEST1234567890` | Sample tracking number |
| `courier_code` | `jne` | Sample courier code |

## 📋 Available Requests

### 🔍 **Core Endpoints**
1. **Get Supported Couriers** - List all available couriers
2. **Track Shipment (POST)** - Track using JSON payload
3. **Track Shipment (GET)** - Track using URL parameters

### 📦 **Courier Examples**
4. **Track JNE Package** - Indonesia's largest courier
5. **Track J&T Express Package** - Popular e-commerce courier
6. **Track SiCepat Package** - Fast delivery service
7. **Track Ninja Express Package** - Same-day delivery
8. **Track Pos Indonesia Package** - National postal service
9. **Track SPX (Shopee Express) Package** - Shopee's courier
10. **Track TIKI Package** - Established courier service
11. **Track GoSend Package** - Gojek's delivery service

### ⚠️ **Error Testing**
12. **Error Test - Invalid Courier** - Test error handling
13. **Error Test - Missing Parameters** - Test validation

## 🧪 Testing Workflow

### Quick Test
1. Select "Get Supported Couriers" request
2. Click **Send**
3. Verify you get list of 20+ couriers

### Full Test Suite
1. Right-click on collection name
2. Select **Run collection**
3. Click **Run Indonesia Shipping Tracker API - RapidAPI**
4. Review all test results

### Individual Courier Testing
1. Select any courier-specific request (e.g., "Track JNE Package")
2. Click **Send**
3. Verify tracking response format

## 📊 Expected Responses

### ✅ Success Response (200)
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
      }
    ],
    "last_update": "2024-01-15T10:30:00"
  },
  "message": "Tracking successful",
  "timestamp": "2024-01-15T10:30:00"
}
```

### ❌ Error Response (400)
```json
{
  "detail": "Ekspedisi 'invalid_courier' tidak didukung"
}
```

## 🔧 Customization

### Add New Test Cases
1. Right-click collection → **Add request**
2. Set method (GET/POST)
3. Add RapidAPI headers:
   - `X-RapidAPI-Key: {{rapidapi_key}}`
   - `X-RapidAPI-Host: {{rapidapi_host}}`
4. Configure URL and body
5. Save request

### Test Different Couriers
Update environment variables:
- `courier_code`: Change to any supported courier (jnt, sicepat, ninja, etc.)
- `tracking_number`: Use different tracking numbers

### Test Real Tracking Numbers
Replace sample tracking numbers with real ones from supported couriers.

## 🚨 Troubleshooting

### Authentication Error (401)
- Verify `rapidapi_key` is correct
- Check RapidAPI subscription status
- Ensure headers are properly set

### Invalid Host Error
- Verify `rapidapi_host` matches your API endpoint
- Check RapidAPI marketplace URL

### Rate Limit Error (429)
- Check your RapidAPI plan limits
- Wait before making more requests
- Consider upgrading plan if needed

### Courier Not Supported (400)
- Use `/couriers` endpoint to get valid courier codes
- Check spelling of courier code
- Refer to supported couriers list

## 📈 Performance Testing

### Load Testing
1. Use Postman Runner
2. Set iterations (e.g., 100)
3. Add delays between requests
4. Monitor response times

### Rate Limit Testing
1. Run multiple requests quickly
2. Observe rate limiting behavior
3. Test different subscription tiers

## 🔗 Quick Links

- **RapidAPI Marketplace**: https://rapidapi.com/
- **API Documentation**: Available in RapidAPI dashboard
- **Subscription Management**: RapidAPI account dashboard
- **Support**: Contact via RapidAPI platform

## 💡 Pro Tips

1. **Save Responses** - Save successful responses as examples
2. **Use Variables** - Leverage environment variables for easy switching
3. **Add Tests** - Write test scripts for automated validation
4. **Monitor Usage** - Track API usage in RapidAPI dashboard
5. **Version Control** - Export collections for team sharing

## 🎯 Next Steps

1. Test all endpoints with your RapidAPI key
2. Integrate successful requests into your application
3. Set up monitoring for production usage
4. Consider upgrading plan based on usage needs