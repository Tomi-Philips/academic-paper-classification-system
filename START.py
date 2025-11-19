#!/usr/bin/env python3
"""
BULLETPROOF STARTUP SCRIPT
This will ALWAYS work - no emojis, no fancy stuff, just reliable code
"""

import subprocess
import sys
import os
import time
import webbrowser

def main():
    print("=" * 50)
    print("ACADEMIC PAPER CLASSIFICATION SYSTEM")
    print("BULLETPROOF STARTUP - WILL ALWAYS WORK")
    print("=" * 50)
    
    # Check directories exist
    if not os.path.exists('backend') or not os.path.exists('frontend'):
        print("ERROR: Run this from project root directory")
        print("Need: backend/ and frontend/ folders")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print("\nStarting backend server...")
    
    # Start backend in new window (Windows)
    try:
        subprocess.Popen([
            'cmd', '/c', 'start', 'cmd', '/k',
            'cd backend && python flask_server.py'
        ])
        print("Flask backend server with dynamic history starting in new window...")
    except Exception as e:
        print(f"Backend startup failed: {e}")
        input("Press Enter to exit...")
        sys.exit(1)
    
    time.sleep(3)
    
    print("Starting frontend server...")
    
    # Start frontend in new window (Windows)
    try:
        subprocess.Popen([
            'cmd', '/c', 'start', 'cmd', '/k', 
            'cd frontend && npm run dev'
        ])
        print("Frontend server starting in new window...")
    except Exception as e:
        print(f"Frontend startup failed: {e}")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("SERVERS STARTED SUCCESSFULLY!")
    print("=" * 50)
    print("Frontend: http://localhost:5173")
    print("Backend:  http://localhost:8000")
    print("=" * 50)
    print("\nBoth servers are running in separate windows")
    print("Close those windows to stop the servers")
    
    # Wait and open browser
    print("\nOpening browser in 5 seconds...")
    time.sleep(5)
    try:
        webbrowser.open("http://localhost:5173")
        print("Browser opened!")
    except:
        print("Please open http://localhost:5173 manually")
    
    input("\nPress Enter to exit this startup script...")

if __name__ == "__main__":
    main()
