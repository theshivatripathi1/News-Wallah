#!/usr/bin/env python3
"""
Articals Wala - Quick Start Script
Starts both backend and frontend with a single command
"""

import subprocess
import sys
import os
import time
import webbrowser
from threading import Thread

def print_banner():
    """Print startup banner"""
    print("""
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   📰  Articals Wala - Daily News India                        ║
║                                                               ║
║   Starting application...                                     ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
    """)

def start_backend():
    """Start the FastAPI backend"""
    print("🚀 Starting Backend API on http://localhost:8000")
    backend_dir = os.path.join(os.path.dirname(__file__), "backend")
    try:
        subprocess.Popen(
            [sys.executable, "main.py"],
            cwd=backend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        print("✅ Backend started successfully!")
    except Exception as e:
        print(f"❌ Error starting backend: {e}")

def start_frontend():
    """Start the Streamlit frontend"""
    print("🎨 Starting Frontend on http://localhost:8501")
    frontend_dir = os.path.join(os.path.dirname(__file__), "frontend")
    try:
        subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "app.py"],
            cwd=frontend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        print("✅ Frontend started successfully!")
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")

def main():
    """Main function"""
    print_banner()
    
    # Start backend
    backend_thread = Thread(target=start_backend)
    backend_thread.start()
    
    # Wait for backend to initialize
    time.sleep(3)
    
    # Start frontend
    frontend_thread = Thread(target=start_frontend)
    frontend_thread.start()
    
    # Wait for frontend to initialize
    time.sleep(5)
    
    print("""
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   ✅ Articals Wala is running!                                ║
║                                                               ║
║   📰 Frontend: http://localhost:8501                          ║
║   🔌 Backend API: http://localhost:8000                       ║
║   📚 API Docs: http://localhost:8000/docs                     ║
║                                                               ║
║   Press Ctrl+C to stop                                        ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
    """)
    
    # Open browser
    try:
        webbrowser.open("http://localhost:8501")
        print("🌐 Opening browser...")
    except:
        pass
    
    # Keep script running
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down Articals Wala...")
        sys.exit(0)

if __name__ == "__main__":
    main()
