# 🚀 Quick Start: Deploy Your Chatbot in 10 Minutes

This guide will help you deploy the NeoStats AI ChatBot to Streamlit Cloud quickly.

## Prerequisites (2 minutes)

1. **Get a Groq API Key** (Free & Fast)
   - Go to: https://console.groq.com/keys
   - Sign up (use Google/GitHub for quick signup)
   - Click "Create API Key"
   - Copy your key (starts with `gsk_...`)

2. **GitHub Account**
   - Sign up at: https://github.com if you don't have one

3. **Streamlit Cloud Account**
   - You'll create this during deployment (uses GitHub login)

## Step-by-Step Deployment (8 minutes)

### Step 1: Prepare Your Repository (3 minutes)

```bash
# Navigate to the project folder
cd "/Users/abhinaychanda/Downloads/NeoStats AI Engineer Use Case"

# Initialize Git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: NeoStats AI ChatBot"

# Create a GitHub repository:
# 1. Go to https://github.com/new
# 2. Repository name: neostats-ai-chatbot
# 3. Make it PUBLIC (required for free tier)
# 4. DO NOT initialize with README
# 5. Click "Create repository"

# Add remote and push (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/neostats-ai-chatbot.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy to Streamlit Cloud (5 minutes)

1. **Go to Streamlit Cloud**
   - Visit: https://streamlit.io/cloud
   - Click "Sign in" → Choose "Continue with GitHub"
   - Authorize Streamlit

2. **Create New App**
   - Click the "New app" button
   - Repository: Select `YOUR_USERNAME/neostats-ai-chatbot`
   - Branch: `main`
   - Main file path: `AI_UseCase/app.py`

3. **Add Your API Key**
   - Click "Advanced settings"
   - In the "Secrets" text area, paste:
   ```toml
   GROQ_API_KEY = "gsk_YOUR_ACTUAL_KEY_HERE"
   GROQ_MODEL = "llama-3.1-70b-versatile"
   ```
   - Replace `gsk_YOUR_ACTUAL_KEY_HERE` with your real Groq API key

4. **Deploy!**
   - Click "Deploy"
   - Wait 2-3 minutes while it builds
   - Your app will be live at: `https://YOUR-APP-NAME.streamlit.app`

### Step 3: Test Your Chatbot

1. Once deployed, you'll see your chatbot interface
2. Click "Chat" in the sidebar
3. Type a message: "Hello! Can you help me?"
4. You should get a response within 1-2 seconds!

## 🎉 Success!

Your chatbot is now live and accessible to anyone with the URL!

**Share your deployment URL**: `https://YOUR-APP-NAME.streamlit.app`

## Common Issues & Quick Fixes

### Issue: "GROQ_API_KEY not found"
**Fix**: 
- Go to your app dashboard
- Click ⚙️ → "Secrets"
- Verify your API key is correct
- Click "Save"

### Issue: "ModuleNotFoundError"
**Fix**: 
- Check that `requirements.txt` is in the repository
- Verify it contains all dependencies
- Redeploy if needed

### Issue: App won't start
**Fix**:
- Check the logs (click "Manage app" → "Logs")
- Common cause: Incorrect file path (should be `AI_UseCase/app.py`)

## Next Steps

- ✅ Customize the system prompt in `app.py`
- ✅ Change the model in secrets (try `llama-3.1-8b-instant` for speed)
- ✅ Add your own branding/colors in `.streamlit/config.toml`
- ✅ Share with friends and colleagues!

## Support

Need help? 
- Check the full [DEPLOYMENT_GUIDE.md](./AI_UseCase/DEPLOYMENT_GUIDE.md)
- Visit Streamlit community: https://discuss.streamlit.io
- Check Groq docs: https://console.groq.com/docs

---

**Total Time**: ~10 minutes from start to deployed chatbot! 🚀

