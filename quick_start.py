#!/usr/bin/env python3
"""
Quick start script - Jalankan API dengan virtual environment
"""

import subprocess
import sys
import os
import venv

def create_venv():
    """Create virtual environment"""
    venv_path = "venv"
    if not os.path.exists(venv_path):
        print("🔧 Creating virtual environment...")
        venv.create(venv_path, with_pip=True)
        print("✅ Virtual environment created!")
    return venv_path

def get_venv_python(venv_path):
    """Get python executable from venv"""
    if sys.platform == "win32":
        return os.path.join(venv_path, "Scripts", "python.exe")
    return os.path.join(venv_path, "bin", "python")

def install_requirements(python_exe):
    """Install dependencies in venv"""
    print("📦 Installing dependencies...")
    subprocess.check_call([python_exe, "-m", "pip", "install", "-r", "requirements.txt"])
    print("✅ Dependencies installed!")

def run_server(python_exe):
    """Run the server"""
    print("🚀 Starting server...")
    print("Server akan berjalan di: http://localhost:8000")
    print("Dokumentasi API: http://localhost:8000/docs")
    print("Tekan Ctrl+C untuk stop server")
    print("-" * 50)
    
    subprocess.run([python_exe, "main.py"])

def main():
    print("🎯 Indonesia Shipping Tracker API - Quick Start")
    print("=" * 50)
    
    if not os.path.exists("requirements.txt"):
        print("❌ File requirements.txt tidak ditemukan!")
        sys.exit(1)
    
    try:
        # Create virtual environment
        venv_path = create_venv()
        python_exe = get_venv_python(venv_path)
        
        # Install dependencies
        install_requirements(python_exe)
        
        # Run server
        run_server(python_exe)
        
    except KeyboardInterrupt:
        print("\n👋 Server stopped!")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()