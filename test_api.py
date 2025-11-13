#!/usr/bin/env python3
"""
Script untuk testing API
"""

import requests
import json
import sys

BASE_URL = "http://localhost:8000"

def test_root():
    """Test endpoint root"""
    print("🧪 Testing root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_couriers():
    """Test endpoint daftar ekspedisi"""
    print("🧪 Testing couriers endpoint...")
    response = requests.get(f"{BASE_URL}/couriers")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Total ekspedisi: {len(data.get('data', {}))}")
    print("Ekspedisi yang didukung:")
    for code, info in data.get('data', {}).items():
        print(f"  - {code}: {info['name']}")
    print()

def test_tracking_post():
    """Test tracking via POST"""
    print("🧪 Testing tracking (POST)...")
    payload = {
        "resi": "TEST123456789",
        "courier": "jne"
    }
    
    response = requests.post(
        f"{BASE_URL}/track",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_tracking_get():
    """Test tracking via GET"""
    print("🧪 Testing tracking (GET)...")
    response = requests.get(f"{BASE_URL}/track/jne/TEST123456789")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_invalid_courier():
    """Test dengan ekspedisi yang tidak valid"""
    print("🧪 Testing invalid courier...")
    payload = {
        "resi": "TEST123456789",
        "courier": "invalid_courier"
    }
    
    response = requests.post(
        f"{BASE_URL}/track",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def main():
    """Jalankan semua test"""
    print("🚀 Memulai testing API Indonesia Shipping Tracker")
    print("=" * 50)
    
    try:
        # Test koneksi ke server
        requests.get(f"{BASE_URL}/", timeout=5)
        print("✅ Server terhubung")
        print()
        
        # Jalankan test
        test_root()
        test_couriers()
        test_tracking_post()
        test_tracking_get()
        test_invalid_courier()
        
        print("✅ Semua test selesai!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Tidak dapat terhubung ke server!")
        print("Pastikan server berjalan di http://localhost:8000")
        print("Jalankan: python main.py atau python run.py")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()