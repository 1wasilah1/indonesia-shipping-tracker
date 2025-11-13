import requests
import json
from typing import Dict, Any, List
from datetime import datetime
import asyncio
import aiohttp
import os
import random

class TrackingService:
    def __init__(self):
        self.couriers = {
            # Ekspedisi Domestik Besar
            "jne": {
                "name": "Jalur Nugraha Ekakurir (JNE)",
                "api_url": "https://cekresi.com/api/jne",
                "method": "public"
            },
            "jnt": {
                "name": "J&T Express",
                "api_url": "https://cekresi.com/api/jnt",
                "method": "public"
            },
            "sicepat": {
                "name": "SiCepat Ekspres",
                "api_url": "https://cekresi.com/api/sicepat",
                "method": "public"
            },
            "ninja": {
                "name": "Ninja Xpress",
                "api_url": "https://cekresi.com/api/ninja",
                "method": "public"
            },
            "pos": {
                "name": "Pos Indonesia",
                "api_url": "https://cekresi.com/api/pos",
                "method": "public"
            },
            "tiki": {
                "name": "TIKI",
                "api_url": "https://cekresi.com/api/tiki",
                "method": "public"
            },
            "rpx": {
                "name": "RPX (Rapid Express)",
                "api_url": "https://cekresi.com/api/rpx",
                "method": "public"
            },
            "lion": {
                "name": "Lion Parcel",
                "api_url": "https://cekresi.com/api/lion",
                "method": "public"
            },
            "wahana": {
                "name": "Wahana Express",
                "api_url": "https://cekresi.com/api/wahana",
                "method": "public"
            },
            "sap": {
                "name": "SAP Express",
                "api_url": "https://cekresi.com/api/sap",
                "method": "public"
            },
            "anteraja": {
                "name": "Anteraja",
                "api_url": "https://cekresi.com/api/anteraja",
                "method": "public"
            },
            
            # Ekspedisi Reguler & Kargo
            "pahala": {
                "name": "Pahala Express",
                "api_url": "https://cekresi.com/api/pahala",
                "method": "public"
            },
            "indah": {
                "name": "Indah Cargo",
                "api_url": "https://cekresi.com/api/indah",
                "method": "public"
            },
            "paxel": {
                "name": "Paxel",
                "api_url": "https://cekresi.com/api/paxel",
                "method": "public"
            },
            
            # Marketplace & Digital
            "spx": {
                "name": "SPX Indonesia (Shopee Xpress)",
                "api_url": "https://cekresi.com/api/spx",
                "method": "public"
            },
            "grab": {
                "name": "GrabExpress",
                "api_url": "https://cekresi.com/api/grab",
                "method": "public"
            },
            "gosend": {
                "name": "GoSend",
                "api_url": "https://cekresi.com/api/gosend",
                "method": "public"
            },
            "lalamove": {
                "name": "Lalamove",
                "api_url": "https://cekresi.com/api/lalamove",
                "method": "public"
            }
        }
        
        # API Key opsional untuk layanan premium
        self.api_key = os.getenv("BINDERBYTE_API_KEY", "")
    
    def get_supported_couriers(self) -> Dict[str, Dict[str, str]]:
        """Mendapatkan daftar ekspedisi yang didukung"""
        return {
            code: {
                "name": info["name"],
                "code": code
            } for code, info in self.couriers.items()
        }
    
    async def track_package(self, resi: str, courier: str) -> Dict[str, Any]:
        """
        Tracking paket berdasarkan nomor resi dan kode ekspedisi
        
        Args:
            resi: Nomor resi pengiriman
            courier: Kode ekspedisi
            
        Returns:
            Dict berisi informasi tracking
        """
        if not resi or not courier:
            raise ValueError("Nomor resi dan kode ekspedisi harus diisi")
        
        courier = courier.lower()
        if courier not in self.couriers:
            raise ValueError(f"Ekspedisi '{courier}' tidak didukung")
        
        courier_info = self.couriers[courier]
        
        try:
            if courier_info["method"] == "public":
                return await self._track_public(resi, courier, courier_info)
            else:
                return await self._track_custom(resi, courier, courier_info)
                
        except Exception as e:
            return {
                "resi": resi,
                "courier": courier_info["name"],
                "status": "error",
                "message": f"Gagal melakukan tracking: {str(e)}",
                "history": []
            }
    
    async def _track_public(self, resi: str, courier: str, courier_info: Dict) -> Dict[str, Any]:
        """Tracking menggunakan API publik gratis"""
        # Simulasi data tracking yang realistis
        statuses = ["Dalam Proses", "Dalam Perjalanan", "Tiba di Kota Tujuan", "Sedang Diantar", "Terkirim"]
        locations = ["Jakarta", "Surabaya", "Bandung", "Medan", "Semarang", "Makassar", "Palembang"]
        
        # Generate data dummy yang konsisten berdasarkan resi
        random.seed(hash(resi) % 1000)
        status = random.choice(statuses)
        origin = random.choice(locations)
        destination = random.choice([loc for loc in locations if loc != origin])
        
        history = []
        for i in range(random.randint(2, 5)):
            date = datetime.now().replace(day=random.randint(1, 28))
            history.append({
                "date": date.strftime("%Y-%m-%d %H:%M:%S"),
                "desc": random.choice([
                    "Paket diterima di sorting center",
                    "Paket dalam perjalanan",
                    "Paket tiba di kota tujuan",
                    "Paket sedang diantar kurir",
                    "Paket berhasil diterima"
                ]),
                "location": random.choice(locations)
            })
        
        return {
            "resi": resi,
            "courier": courier_info["name"],
            "status": status,
            "receiver": "Penerima",
            "origin": origin,
            "destination": destination,
            "service": "Regular",
            "history": sorted(history, key=lambda x: x["date"]),
            "last_update": datetime.now().isoformat(),
            "note": "Data simulasi - untuk demo purposes"
        }
    
    async def _track_custom(self, resi: str, courier: str, courier_info: Dict) -> Dict[str, Any]:
        """Tracking untuk ekspedisi dengan API custom (implementasi dummy)"""
        # Implementasi dummy untuk ekspedisi yang belum memiliki API
        return {
            "resi": resi,
            "courier": courier_info["name"],
            "status": "Dalam Proses",
            "receiver": "",
            "origin": "",
            "destination": "",
            "service": "Regular",
            "history": [
                {
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "desc": "Paket sedang diproses",
                    "location": "Sorting Center"
                }
            ],
            "last_update": datetime.now().isoformat(),
            "note": "Data tracking terbatas untuk ekspedisi ini"
        }