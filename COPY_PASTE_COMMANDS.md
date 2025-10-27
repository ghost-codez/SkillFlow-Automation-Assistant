# 📋 Copy & Paste Commands

## Just Copy and Paste These Commands!

### **Step 1: Activate Virtual Environment**

```bash
source venv/bin/activate
```

### **Step 2: Edit .env File**

```bash
nano .env
```

Then add this line (get key from https://platform.openai.com/api-keys):

```
OPENAI_API_KEY=sk-your-actual-key-here
```

Save: Press `Ctrl+X`, then `Y`, then `Enter`

---

## **Choose Your Interface**

### **Option A: Web Interface (Recommended)** 🌐

**Terminal 1 - Copy and paste:**
```bash
python api.py
```

**Terminal 2 - Copy and paste:**
```bash
open index.html
```

Done! Your web interface opens automatically. 🎉

---

### **Option B: CLI Interface** 🖥️

**Terminal 1 - Copy and paste:**
```bash
python main.py
```

Follow the menu prompts.

---

## **All-in-One Commands**

### **Web Interface (one line):**
```bash
source venv/bin/activate && python api.py
```

Then in another terminal:
```bash
open index.html
```

### **CLI Interface (one line):**
```bash
source venv/bin/activate && python main.py
```

---

## **Useful Commands**

Check if API is running:
```bash
curl http://localhost:8000/health
```

View API documentation:
```
http://localhost:8000/docs
```

Kill process on port 8000:
```bash
lsof -i :8000
kill -9 <PID>
```

---

## **That's It!**

Just copy and paste the commands above and you're ready to go! 🚀

