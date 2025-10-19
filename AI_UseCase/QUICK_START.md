# 🚀 Quick Start Guide - Research Assistant AI

Get your AI chatbot running in **5 minutes**!

## ⚡ Local Setup (3 Steps)

### Step 1: Install Dependencies
```bash
cd AI_UseCase
pip install -r requirements.txt
```

### Step 2: Configure API Key
```bash
# Copy the example secrets file
cp .streamlit/secrets.toml.example .streamlit/secrets.toml

# Edit the file and add your Groq API key
# Get free API key from: https://console.groq.com/keys
```

Edit `.streamlit/secrets.toml`:
```toml
GROQ_API_KEY = "gsk_YOUR_ACTUAL_KEY_HERE"
GROQ_MODEL = "llama-3.1-70b-versatile"
```

### Step 3: Run the App
```bash
streamlit run app.py
```

**Done!** Open http://localhost:8501 in your browser 🎉

---

## 🌐 Streamlit Cloud Deployment (5 Steps)

### Step 1: Get Groq API Key
1. Go to https://console.groq.com/keys
2. Sign up (free)
3. Create API key
4. Copy the key (starts with `gsk_`)

### Step 2: Push to GitHub
```bash
git init
git add .
git commit -m "Research Assistant AI - NeoStats Challenge"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/neostats-ai-chatbot.git
git push -u origin main
```

### Step 3: Deploy on Streamlit Cloud
1. Go to https://streamlit.io/cloud
2. Click **"New app"**
3. Select your GitHub repository
4. Configure:
   - **Branch**: `main`
   - **Main file path**: `AI_UseCase/app.py`

### Step 4: Add Secrets
Click **"Advanced settings"** → **"Secrets"**, then paste:
```toml
GROQ_API_KEY = "gsk_YOUR_ACTUAL_KEY_HERE"
GROQ_MODEL = "llama-3.1-70b-versatile"
```

### Step 5: Deploy!
Click **"Deploy"** and wait 2-3 minutes.

**Your app will be live at**: `https://YOUR-APP-NAME.streamlit.app`

---

## 🎯 Quick Test

### Test 1: Basic Chat
```
Ask: "What is machine learning?"
Expected: AI responds with explanation
```

### Test 2: RAG (Document Upload)
```
1. Click "Browse files" in sidebar
2. Upload a PDF or TXT file
3. Click "Process Documents"
4. Ask: "Summarize this document"
Expected: AI analyzes your uploaded file
```

### Test 3: Web Search
```
Ask: "What are the latest AI trends in 2025?"
Expected: AI searches web and provides current information
```

### Test 4: Response Modes
```
1. Select "Concise" mode
2. Ask: "Explain quantum computing"
Expected: Brief 2-3 sentence answer

1. Switch to "Detailed" mode
2. Ask same question
Expected: Comprehensive explanation
```

---

## 🐛 Troubleshooting

### "GROQ_API_KEY not found"
**Fix**: Add your API key to `.streamlit/secrets.toml`

### "Module not found"
**Fix**: Install dependencies: `pip install -r requirements.txt`

### "Failed to initialize embeddings"
**Fix**: First time downloading model (takes 1-2 mins), wait and retry

### Streamlit Cloud deployment fails
**Fix**: Check that secrets are added in Advanced Settings

---

## 📊 Project Features

✅ **RAG**: Upload PDF/DOCX/TXT and ask questions  
✅ **Web Search**: Auto-searches for current information  
✅ **Response Modes**: Toggle Concise/Detailed  
✅ **Multi-file Support**: Upload multiple documents  
✅ **Smart Context**: Combines documents + web results  

---

## 📞 Need Help?

- **Documentation**: Check `README_COMPLETE.md`
- **Deployment**: See `DEPLOYMENT_GUIDE.md`
- **Groq Docs**: https://console.groq.com/docs
- **Streamlit Docs**: https://docs.streamlit.io

---

## 🎉 You're All Set!

Your Research Assistant AI is ready to use. Start by uploading some documents and asking questions!

**Use Case**: Perfect for researchers, students, and professionals who need to analyze documents and access current information quickly.

