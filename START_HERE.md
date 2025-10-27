# 🚀 START HERE - SkillFlow Quick Start

## The Simplest Way to Get Started

### **3 Simple Steps:**

#### **Step 1: Activate Virtual Environment**
```bash
source venv/bin/activate
```
You should see `(venv)` in your terminal prompt.

#### **Step 2: Add Your API Key**
```bash
nano .env
```
Add this line (get key from https://platform.openai.com/api-keys):
```
OPENAI_API_KEY=sk-your-actual-key-here
```
Save: `Ctrl+X` → `Y` → `Enter`

#### **Step 3: Choose Your Interface**

---

## **Option A: Web Interface (Recommended)** 🌐

**Terminal 1:**
```bash
python api.py
```

**Terminal 2 (new window):**
```bash
open index.html
```

Done! Your web interface opens automatically.

---

## **Option B: CLI Interface** 🖥️

**Terminal 1:**
```bash
python main.py
```

Follow the menu prompts.

---

## **What You Can Do**

### **Discovery** 🔍
- Describe your workflow
- Get automation opportunities
- See ROI analysis

### **Automation** ⚙️
- Describe what to automate
- Get production-ready code
- See key distinctions

### **Learning** 📚
- Share your experience
- Get skill assessment
- Get learning recommendations

---

## **Troubleshooting**

| Problem | Solution |
|---------|----------|
| "ModuleNotFoundError" | Run: `source venv/bin/activate` |
| "Failed to fetch" | Make sure API is running: `python api.py` |
| "OPENAI_API_KEY not found" | Edit `.env` and add your key |
| Port 8000 in use | Run: `lsof -i :8000` then `kill -9 <PID>` |

---

## **That's It!**

You're ready to use SkillFlow! 🎉

For more details, see:
- `QUICK_START.md` - Detailed guide
- `WEB_INTERFACE_GUIDE.md` - Web interface details
- `SKILLFLOW_SETUP.md` - Full setup

