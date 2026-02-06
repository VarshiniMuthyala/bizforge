# 🚀 BizForge - Quick Start Guide

## Method 1: Automatic Setup (Easiest!)

1. **Double-click** `INSTALL_AND_RUN.bat` in the `bizforge` folder
2. Follow the prompts
3. Add your API keys when prompted
4. Server will start automatically!

## Method 2: Manual Setup

### Step 1: Install Python (if not installed)

**Option A - Microsoft Store (Recommended):**
1. Open Microsoft Store
2. Search "Python 3.12"
3. Click "Get" or "Install"

**Option B - Official Website:**
1. Go to https://www.python.org/downloads/
2. Download Python 3.10 or higher
3. **IMPORTANT**: Check "Add Python to PATH" during installation!

### Step 2: Open PowerShell

1. Open File Explorer
2. Navigate to: `C:\Users\muthy\OneDrive\Desktop\Genai\bizforge`
3. Click in the address bar
4. Type `powershell` and press Enter

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Setup API Keys

```powershell
# Copy example file
copy .env.example .env

# Open .env in notepad
notepad .env
```

Add your API keys:
- **Groq API Key**: https://console.groq.com (free, required)
- **Hugging Face Token**: https://huggingface.co/settings/tokens (free, optional)

### Step 5: Run the Server

```powershell
python start.py
```

### Step 6: Open Browser

Visit: **http://localhost:8000**

---

## 🌐 URLs

| What | URL |
|------|-----|
| Main App | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| Health Check | http://localhost:8000/api/health |

---

## 🚨 Troubleshooting

### "Python not found"
- Install Python from Microsoft Store or python.org
- Make sure "Add to PATH" was checked during installation
- Restart your computer after installation

### "pip not found"
```powershell
python -m ensurepip --upgrade
```

### "Port 8000 already in use"
Edit `start.py` and change:
```python
port=8000,  # Change to 8001
```

### "Module not found"
```powershell
pip install -r requirements.txt
```

### Still having issues?
Try using `py` instead of `python`:
```powershell
py -m pip install -r requirements.txt
py start.py
```

---

## 📝 What You Need

1. ✅ Python 3.10+ installed
2. ✅ Groq API key (free at console.groq.com)
3. ✅ Hugging Face token (optional, free at huggingface.co)

---

## 🎯 First Time Setup Checklist

- [ ] Install Python
- [ ] Open PowerShell in bizforge folder
- [ ] Run: `pip install -r requirements.txt`
- [ ] Copy `.env.example` to `.env`
- [ ] Add API keys to `.env`
- [ ] Run: `python start.py`
- [ ] Visit: http://localhost:8000
- [ ] Create account and start using!

---

**Need help?** Check README.md for detailed documentation!
