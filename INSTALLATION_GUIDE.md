# 🚀 Installation Guide - Academic Paper Classification System

## 📋 **WHEN COPYING TO A NEW SYSTEM**

When you copy this project to a new computer, you need to install the dependencies. Here's how:

### 🎯 **AUTOMATIC SETUP (RECOMMENDED)**

#### **Method 1: Double-click SETUP.bat**
1. Copy the entire project folder to the new system
2. Double-click `SETUP.bat` 
3. Wait for automatic installation
4. When complete, double-click `START.bat` to run

#### **Method 2: Run Python Setup**
```bash
python SETUP.py
```

### 🔧 **MANUAL SETUP (If Automatic Fails)**

#### **Step 1: Install Prerequisites**
1. **Python 3.8+**: Download from https://python.org/
   - ✅ **IMPORTANT**: Check "Add Python to PATH" during installation
2. **Node.js**: Download from https://nodejs.org/

#### **Step 2: Install Python Dependencies**
```bash
cd backend
pip install flask flask-cors PyPDF2 requests numpy scikit-learn pandas
```

If that fails, try:
```bash
pip install --user flask flask-cors PyPDF2 requests numpy scikit-learn pandas
```

#### **Step 3: Install Frontend Dependencies**
```bash
cd frontend
npm install
```

#### **Step 4: Start the System**
```bash
# Go back to project root
cd ..
# Start the system
START.bat
```

## 🔍 **TROUBLESHOOTING COMMON ISSUES**

### ❌ **"ModuleNotFoundError: No module named 'PyPDF2'"**
**Solution:**
```bash
pip install PyPDF2
```
Or run the setup script: `SETUP.bat`

### ❌ **"python is not recognized"**
**Solution:**
1. Reinstall Python from https://python.org/
2. ✅ **Check "Add Python to PATH"** during installation
3. Restart command prompt

### ❌ **"node is not recognized"**
**Solution:**
1. Install Node.js from https://nodejs.org/
2. Restart command prompt

### ❌ **"npm install failed"**
**Solution:**
```bash
cd frontend
npm cache clean --force
npm install
```

### ❌ **"Permission denied" or "Access denied"**
**Solution:**
1. Run command prompt as Administrator
2. Or use `--user` flag: `pip install --user [package]`

### ❌ **Backend starts but frontend shows "Connection Refused"**
**Solution:**
1. Wait 10-15 seconds for backend to fully start
2. Check if backend is running: http://localhost:8000/api/health
3. Restart both servers

## 🎯 **SYSTEM REQUIREMENTS**

### **Minimum Requirements:**
- Windows 10/11 (or Linux/Mac)
- Python 3.8 or higher
- Node.js 16 or higher
- 4GB RAM
- 2GB free disk space

### **Recommended:**
- Python 3.9+
- Node.js 18+
- 8GB RAM
- SSD storage

## 📁 **WHAT TO COPY TO NEW SYSTEM**

Copy the **entire project folder** including:
- ✅ All files and folders
- ✅ `backend/` folder with all contents
- ✅ `frontend/` folder with all contents
- ✅ `START.bat` and `SETUP.bat`
- ✅ All `.md` files

**DO NOT copy:**
- ❌ `node_modules/` (will be recreated)
- ❌ `backend/venv/` (will be recreated)
- ❌ `__pycache__/` folders

## 🚀 **QUICK START CHECKLIST**

When setting up on a new system:

1. ☐ Copy entire project folder
2. ☐ Double-click `SETUP.bat` (or run `python SETUP.py`)
3. ☐ Wait for installation to complete
4. ☐ Double-click `START.bat` to run
5. ☐ Browser should open to http://localhost:5173
6. ☐ Test by submitting a paper

## 🎉 **SUCCESS INDICATORS**

You'll know it's working when:
- ✅ Backend shows: "Flask API Server with Dynamic History"
- ✅ Frontend opens in browser at http://localhost:5173
- ✅ You can submit papers and see results
- ✅ History page shows your submissions
- ✅ No "Connection Refused" errors

## 📞 **STILL HAVING ISSUES?**

If you're still having problems:

1. **Check Prerequisites**: Make sure Python and Node.js are installed and in PATH
2. **Run Setup Again**: Try `SETUP.bat` or `python SETUP.py`
3. **Manual Installation**: Follow the manual setup steps above
4. **Check Ports**: Make sure ports 8000 and 5173 are not in use
5. **Restart**: Restart your computer and try again

**The system is designed to work on any Windows system with Python and Node.js installed!**
