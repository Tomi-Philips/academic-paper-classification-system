#!/usr/bin/env python3
"""
Automatic Setup Script for Academic Paper Classification System
Installs all dependencies and prepares the system for first run
"""

import subprocess
import sys
import os

def check_command(command):
    """Check if a command is available"""
    try:
        subprocess.run([command, '--version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def install_python_packages():
    """Install required Python packages"""
    packages = [
        'flask',
        'flask-cors', 
        'PyPDF2',
        'requests',
        'numpy',
        'scikit-learn',
        'pandas'
    ]
    
    print("Installing Python packages...")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install'] + packages, check=True)
        print("✅ Python packages installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("⚠️ Failed with pip, trying with --user flag...")
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', '--user'] + packages, check=True)
            print("✅ Python packages installed successfully with --user!")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install Python packages")
            return False

def install_node_packages():
    """Install Node.js packages"""
    print("Installing Node.js packages...")
    try:
        os.chdir('frontend')
        subprocess.run(['npm', 'install'], check=True)
        os.chdir('..')
        print("✅ Node.js packages installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install Node.js packages")
        return False

def main():
    print("=" * 60)
    print("ACADEMIC PAPER CLASSIFICATION SYSTEM")
    print("AUTOMATIC SETUP FOR NEW SYSTEMS")
    print("=" * 60)

    # Refresh environment variables (especially PATH) in case Node.js was just installed
    print("Refreshing environment variables...")
    try:
        result = subprocess.run('powershell -Command "[System.Environment]::GetEnvironmentVariable(\'Path\',\'Machine\') + \';\' + [System.Environment]::GetEnvironmentVariable(\'Path\',\'User\')"', capture_output=True, text=True, shell=True)
        if result.returncode == 0:
            new_path = result.stdout.strip()
            print("New PATH:", new_path[:200])
            os.environ['PATH'] = new_path
            print("✅ Environment refreshed")
        else:
            print("⚠️ Could not refresh environment, proceeding anyway")
    except Exception as e:
        print(f"⚠️ Error refreshing environment: {e}, proceeding anyway")

    # Check prerequisites
    print("Checking prerequisites...")
    
    if not check_command('python'):
        print("❌ Python is not installed or not in PATH")
        print("Please install Python from https://python.org/")
        print("Make sure to check 'Add Python to PATH' during installation")
        input("Press Enter to exit...")
        sys.exit(1)
    
    if not check_command('node'):
        print("❌ Node.js is not installed or not in PATH")
        print("Please install Node.js from https://nodejs.org/")
        input("Press Enter to exit...")
        sys.exit(1)

    if not check_command('npm'):
        print("❌ npm is not installed or not in PATH")
        print("npm should be included with Node.js installation.")
        print("Please reinstall Node.js from https://nodejs.org/ or check your PATH.")
        input("Press Enter to exit...")
        sys.exit(1)

    print("✅ Prerequisites check passed!")
    print()
    
    # Install dependencies
    success = True
    
    if not install_python_packages():
        success = False
    
    if not install_node_packages():
        success = False
    
    print()
    print("=" * 60)
    if success:
        print("🎉 SETUP COMPLETE!")
        print("=" * 60)
        print()
        print("Your system is now ready to run!")
        print()
        print("To start the application:")
        print("1. Double-click START.bat")
        print("2. Or run: python START.py")
        print()
        print("The application will open at: http://localhost:5173")
    else:
        print("❌ SETUP FAILED!")
        print("=" * 60)
        print("Please check the error messages above and try again.")
        print("You may need to run as administrator or check your installations.")
    
    print()
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
