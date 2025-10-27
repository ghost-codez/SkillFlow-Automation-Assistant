# 🚀 SkillFlow Quick Start Guide

## Step-by-Step Instructions

### **STEP 1: Check Your Environment** ✅

First, verify you're in the right directory:

```bash
pwd
# Should show: /Users/ghzoo/Documents/augment-projects/SkillFlow Automation Assistant prototype
```

### **STEP 2: Activate Virtual Environment** 🔧

Activate the Python virtual environment:

```bash
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal prompt.

### **STEP 3: Check Dependencies** 📦

Verify all required packages are installed:

```bash
pip list | grep -E "fastapi|uvicorn|anthropic|openai|python-dotenv"
```

If any are missing, install them:

```bash
pip install -r requirements.txt
```

### **STEP 4: Set Up Your API Key** 🔑

Edit the `.env` file and add your OpenAI API key:

```bash
# Open the .env file
nano .env
```

Add this line (replace with your actual key):
```
OPENAI_API_KEY=sk-your-actual-key-here
```

Save and exit (Ctrl+X, then Y, then Enter).

**Don't have an API key?** Get one at: https://platform.openai.com/api-keys

### **STEP 5: Choose Your Interface** 🎯

You have **TWO options**:

---

## **OPTION A: Web Interface (Recommended)** 🌐

### Terminal 1: Start the API Server

```bash
# Make sure you're in the project directory
cd /Users/ghzoo/Documents/augment-projects/SkillFlow\ Automation\ Assistant\ prototype

# Activate virtual environment
source venv/bin/activate

# Start the API
python api.py
```

You should see:
```
======================================================================
║              SkillFlow API with Thesys C1 Generative UI            ║
║                      URL: http://localhost:8000                    ║
║                   Docs: http://localhost:8000/docs                 ║
======================================================================
```

### Terminal 2: Open the Web Interface

**Option A1: Direct Open**
```bash
open index.html
```

**Option A2: Serve with Python**
```bash
# Open a NEW terminal window
cd /Users/ghzoo/Documents/augment-projects/SkillFlow\ Automation\ Assistant\ prototype

# Start a simple web server
python -m http.server 3000
```

Then open your browser and visit:
```
http://localhost:3000
```

### Using the Web Interface

1. **Discovery Workflow**
   - Click the "🔍 Discovery" card
   - Describe your workflow
   - Click "Analyze Workflow"
   - See automation opportunities

2. **Code Generation**
   - Click the "⚙️ Automation" card
   - Describe what to automate
   - Select skill level
   - Click "Generate Code"

3. **Skill Assessment**
   - Click the "📚 Learning" card
   - Describe your experience
   - Click "Assess My Skills"

---

## **OPTION B: CLI Interface** 🖥️

### Terminal 1: Run the CLI

```bash
# Make sure you're in the project directory
cd /Users/ghzoo/Documents/augment-projects/SkillFlow\ Automation\ Assistant\ prototype

# Activate virtual environment
source venv/bin/activate

# Run the CLI
python main.py
```

You should see:
```
╔════════════════════════════════════════════════════════════════════════════╗
║                    SkillFlow Automation Assistant                          ║
║                                                                            ║
║                    1. Discovery - Find automation opportunities            ║
║                    2. Automation - Generate automation code                ║
║                    3. Learning - Assess skills and get learning path       ║
║                    4. Exit - Quit the application                          ║
╚════════════════════════════════════════════════════════════════════════════╝
```

### Using the CLI

1. Type `1` for Discovery
2. Type `2` for Automation
3. Type `3` for Learning
4. Type `4` to Exit

Follow the prompts for each workflow.

---

## 🎯 Recommended: Start with Web Interface

The web interface is more visual and easier to use:

```bash
# Terminal 1: Start API
source venv/bin/activate
python api.py

# Terminal 2: Open web interface
open index.html
```

---

## ✅ Verification Checklist

- [ ] Virtual environment activated (see `(venv)` in prompt)
- [ ] `.env` file has `OPENAI_API_KEY` set
- [ ] API server running (if using web interface)
- [ ] Web interface or CLI started
- [ ] Can see the interface in browser or terminal

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'dotenv'"

**Solution:** Activate virtual environment first
```bash
source venv/bin/activate
```

### "Failed to fetch" error in web interface

**Solution:** Make sure API is running in another terminal
```bash
python api.py
```

### "OPENAI_API_KEY not found"

**Solution:** Add your key to `.env` file
```bash
nano .env
# Add: OPENAI_API_KEY=sk-your-key-here
```

### Port 8000 already in use

**Solution:** Kill the process using port 8000
```bash
lsof -i :8000
kill -9 <PID>
```

### Port 3000 already in use

**Solution:** Use a different port
```bash
python -m http.server 4000
# Then visit: http://localhost:4000
```

---

## 📚 Next Steps

1. **Try all three workflows** to see what SkillFlow can do
2. **Check API documentation** at http://localhost:8000/docs
3. **Read the guides** for more details:
   - `WEB_INTERFACE_GUIDE.md` - Web interface guide
   - `SKILLFLOW_SETUP.md` - Full setup guide
   - `README.md` - Project overview

---

## 🎉 You're Ready!

Pick your interface and start exploring:

**Web Interface:**
```bash
# Terminal 1
source venv/bin/activate && python api.py

# Terminal 2
open index.html
```

**CLI Interface:**
```bash
source venv/bin/activate && python main.py
```

Enjoy! 🚀

