# 🚀 Complete Deployment Guide - NeoStats AI ChatBot

This guide provides detailed instructions for deploying the NeoStats AI ChatBot to Streamlit Cloud.

## 📋 Pre-Deployment Checklist

- [ ] Python application tested locally
- [ ] All dependencies listed in requirements.txt
- [ ] API keys obtained from Groq (or other providers)
- [ ] GitHub account created
- [ ] Streamlit Cloud account created (free tier available)

## 🎯 Quick Deployment Steps

### 1. Test Locally First

```bash
# Navigate to the project directory
cd "AI_UseCase"

# Install dependencies
pip install -r requirements.txt

# Create secrets file
cp .streamlit/secrets.toml.example .streamlit/secrets.toml

# Edit secrets.toml and add your API key
# GROQ_API_KEY = "gsk_your_actual_api_key_here"
# GROQ_MODEL = "llama-3.1-70b-versatile"

# Run the app
streamlit run app.py
```

Test at: http://localhost:8501

### 2. Prepare Git Repository

```bash
# Initialize Git (if not done)
cd "NeoStats AI Engineer Use Case"
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: NeoStats AI ChatBot with LangChain"

# Create repository on GitHub
# Go to https://github.com/new
# Repository name: neostats-ai-chatbot (or your choice)
# Make it Public or Private
# DO NOT initialize with README (we already have one)

# Add remote and push
git remote add origin https://github.com/YOUR_USERNAME/neostats-ai-chatbot.git
git branch -M main
git push -u origin main
```

### 3. Deploy to Streamlit Cloud

#### Option A: Via Web Interface (Recommended)

1. **Go to Streamlit Cloud**
   - Visit: https://streamlit.io/cloud
   - Click "Sign in" → Use GitHub account

2. **Create New App**
   - Click "New app" button
   - Select your repository: `YOUR_USERNAME/neostats-ai-chatbot`
   - Branch: `main`
   - Main file path: `AI_UseCase/app.py`

3. **Configure Advanced Settings**
   - Click "Advanced settings" before deploying
   - Python version: 3.11 (recommended)
   - Add secrets:
   ```toml
   GROQ_API_KEY = "gsk_your_actual_api_key_here"
   GROQ_MODEL = "llama-3.1-70b-versatile"
   ```

4. **Deploy**
   - Click "Deploy!"
   - Wait 2-5 minutes for deployment
   - Your app will be live at: `https://YOUR-APP-NAME.streamlit.app`

#### Option B: Via CLI (Advanced)

```bash
# Install Streamlit CLI
pip install streamlit

# Login to Streamlit Cloud
streamlit login

# Deploy
streamlit deploy AI_UseCase/app.py
```

### 4. Post-Deployment Configuration

1. **Custom Domain** (Optional)
   - Go to App Settings → General
   - Add custom domain if desired

2. **Update Secrets**
   - Settings → Secrets
   - Edit secrets without redeploying

3. **Monitor Usage**
   - Settings → Analytics
   - View app metrics and usage

## 🔑 Getting API Keys

### Groq (Recommended - Fast & Free)

1. Visit: https://console.groq.com/keys
2. Sign up/Login
3. Click "Create API Key"
4. Copy the key (starts with `gsk_`)
5. Add to Streamlit secrets

### OpenAI (Alternative)

1. Visit: https://platform.openai.com/api-keys
2. Sign up/Login
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)
5. Add to secrets as `OPENAI_API_KEY`

### Google Gemini (Alternative)

1. Visit: https://aistudio.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Copy the key
5. Add to secrets as `GOOGLE_API_KEY`

## 🎨 Customization Options

### Update Theme

Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor="#YOUR_COLOR"
backgroundColor="#YOUR_BACKGROUND"
```

### Modify System Prompt

Edit `app.py` line 115:
```python
system_prompt = "You are a helpful AI assistant specialized in..."
```

### Change Model

Update secrets:
```toml
GROQ_MODEL = "llama-3.1-8b-instant"  # For faster responses
```

## 🐛 Common Issues & Solutions

### Issue 1: ModuleNotFoundError

**Problem**: Missing dependencies
**Solution**: 
```bash
# Add missing package to requirements.txt
echo "package-name==version" >> requirements.txt
git add requirements.txt
git commit -m "Add missing dependency"
git push
```

### Issue 2: API Key Not Found

**Problem**: Secrets not configured
**Solution**:
- Go to Streamlit Cloud → Your App → Settings → Secrets
- Add/verify GROQ_API_KEY
- Save and restart app

### Issue 3: Import Errors

**Problem**: Path issues with imports
**Solution**: Already handled with `sys.path.insert` in models/llm.py

### Issue 4: Rate Limiting

**Problem**: Too many API calls
**Solution**:
- Implement caching with `@st.cache_data`
- Add rate limiting logic
- Monitor API usage

### Issue 5: Deployment Fails

**Problem**: Build errors
**Solution**:
- Check logs in Streamlit Cloud
- Verify Python version compatibility
- Test locally first

## 📊 Monitoring & Maintenance

### Check Logs

Streamlit Cloud Dashboard → Your App → Logs
- View real-time logs
- Debug errors
- Monitor performance

### Update Application

```bash
# Make changes locally
git add .
git commit -m "Update: description of changes"
git push

# Streamlit Cloud auto-deploys on push
```

### Backup Configuration

```bash
# Export secrets locally (don't commit!)
cp .streamlit/secrets.toml secrets.backup.toml

# Store securely (password manager, encrypted storage)
```

## 🔒 Security Best Practices

1. **Never commit secrets**
   - Use .gitignore
   - Keep secrets.toml out of version control

2. **Use environment-specific keys**
   - Development key for local testing
   - Production key for deployed app

3. **Rotate keys regularly**
   - Change API keys every 90 days
   - Update in Streamlit Cloud secrets

4. **Monitor usage**
   - Set up billing alerts
   - Track API consumption
   - Review access logs

## 📈 Scaling Considerations

### Free Tier Limits (Streamlit Cloud)

- 1 app per user (free)
- 1GB RAM
- 1 CPU core
- Public repository required

### Upgrade Options

- Streamlit Cloud Pro: Multiple apps, private repos
- Self-hosted: Deploy on AWS/GCP/Azure
- Docker: Containerize for any platform

## 🎓 Next Steps

After deployment:

1. ✅ Test all features in production
2. ✅ Share app URL with stakeholders
3. ✅ Gather user feedback
4. ✅ Monitor performance metrics
5. ✅ Plan feature enhancements

## 📞 Support Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **LangChain Docs**: https://python.langchain.com
- **Groq Docs**: https://console.groq.com/docs
- **Community Forum**: https://discuss.streamlit.io

## 🎉 Success!

Your chatbot is now deployed and accessible worldwide! 

**Deployment URL**: `https://YOUR-APP-NAME.streamlit.app`

Share this link with users and start collecting feedback!

---

**Questions?** Check the troubleshooting section or review provider documentation.

