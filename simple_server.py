#!/usr/bin/env python3
"""
Simple HTTP server tanpa dependencies kompleks
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse
from datetime import datetime
import random

class TrackingHandler(BaseHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        self.couriers = {
            "jne": "Jalur Nugraha Ekakurir (JNE)",
            "jnt": "J&T Express", 
            "sicepat": "SiCepat Ekspres",
            "ninja": "Ninja Xpress",
            "pos": "Pos Indonesia",
            "tiki": "TIKI",
            "rpx": "RPX (Rapid Express)",
            "lion": "Lion Parcel",
            "wahana": "Wahana Express",
            "sap": "SAP Express",
            "anteraja": "Anteraja",
            "pahala": "Pahala Express",
            "indah": "Indah Cargo",
            "paxel": "Paxel",
            "spx": "SPX Indonesia (Shopee Xpress)",
            "grab": "GrabExpress",
            "gosend": "GoSend",
            "lalamove": "Lalamove"
        }
        super().__init__(*args, **kwargs)
    
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {
                "message": "Indonesia Shipping Tracker API",
                "version": "1.0.0",
                "supported_couriers": len(self.couriers)
            }
            self.wfile.write(json.dumps(response).encode())
            
        elif self.path == "/couriers":
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {
                "success": True,
                "data": {code: {"name": name, "code": code} for code, name in self.couriers.items()},
                "message": "Daftar ekspedisi berhasil diambil"
            }
            self.wfile.write(json.dumps(response).encode())
            
        elif self.path.startswith("/track/"):
            parts = self.path.split("/")
            if len(parts) >= 4:
                courier = parts[2]
                resi = parts[3]
                self.handle_tracking(courier, resi)
            else:
                self.send_error(400, "Format: /track/{courier}/{resi}")
        else:
            self.send_error(404, "Not Found")
    
    def do_POST(self):
        if self.path == "/track":
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            try:
                data = json.loads(post_data.decode('utf-8'))
                courier = data.get('courier')
                resi = data.get('resi')
                if courier and resi:
                    self.handle_tracking(courier, resi)
                else:
                    self.send_error(400, "resi dan courier harus diisi")
            except json.JSONDecodeError:
                self.send_error(400, "Invalid JSON")
        else:
            self.send_error(404, "Not Found")
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def handle_tracking(self, courier, resi):
        if courier not in self.couriers:
            self.send_error(400, f"Ekspedisi '{courier}' tidak didukung")
            return
        
        # Generate dummy data
        random.seed(hash(resi) % 1000)
        statuses = ["Dalam Proses", "Dalam Perjalanan", "Tiba di Kota Tujuan", "Sedang Diantar", "Terkirim"]
        locations = ["Jakarta", "Surabaya", "Bandung", "Medan", "Semarang"]
        
        tracking_data = {
            "resi": resi,
            "courier": self.couriers[courier],
            "status": random.choice(statuses),
            "receiver": "Penerima",
            "origin": random.choice(locations),
            "destination": random.choice(locations),
            "service": "Regular",
            "history": [
                {
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "desc": "Paket sedang diproses",
                    "location": random.choice(locations)
                }
            ],
            "last_update": datetime.now().isoformat(),
            "note": "Data simulasi - untuk demo"
        }
        
        response = {
            "success": True,
            "data": tracking_data,
            "message": "Tracking berhasil",
            "timestamp": datetime.now().isoformat()
        }
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())

def run_server(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, TrackingHandler)
    print(f"🚀 Server berjalan di http://localhost:{port}")
    print("📖 Test dengan:")
    print(f"  curl http://localhost:{port}/")
    print(f"  curl http://localhost:{port}/couriers")
    print(f"  curl http://localhost:{port}/track/jne/TEST123")
    print("Tekan Ctrl+C untuk stop")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 Server stopped!")

if __name__ == "__main__":
    run_server()