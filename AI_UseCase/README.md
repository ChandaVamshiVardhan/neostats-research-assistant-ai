# NeoStats AI ChatBot - Multi-Provider LangChain Application

A sophisticated AI chatbot built with Streamlit and LangChain, supporting multiple LLM providers (Groq, OpenAI, Google Gemini).

## 🚀 Features

- **Multi-Provider Support**: Seamlessly switch between Groq, OpenAI, and Google Gemini
- **Interactive UI**: Modern, responsive Streamlit interface
- **Conversation History**: Maintains context throughout your chat session
- **Customizable System Prompts**: Tailor the AI's personality and behavior
- **Easy Configuration**: Simple setup with environment variables or Streamlit secrets

## 📋 Prerequisites

- Python 3.8 or higher
- API key from at least one provider:
  - [Groq API Key](https://console.groq.com/keys) (Recommended - Fast & Free)
  - [OpenAI API Key](https://platform.openai.com/api-keys)
  - [Google Gemini API Key](https://aistudio.google.com/app/apikey)

## 🛠️ Local Installation

1. **Clone the repository**
   ```bash
   cd AI_UseCase
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Keys**
   
   Create a `.streamlit/secrets.toml` file:
   ```bash
   cp .streamlit/secrets.toml.example .streamlit/secrets.toml
   ```
   
   Edit `.streamlit/secrets.toml` and add your API keys:
   ```toml
   GROQ_API_KEY = "your-groq-api-key-here"
   GROQ_MODEL = "llama-3.1-70b-versatile"
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Access the chatbot**
   
   Open your browser and navigate to `http://localhost:8501`

## 🌐 Deployment to Streamlit Cloud

### Step 1: Prepare Your Repository

1. Initialize Git (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit - NeoStats AI ChatBot"
   ```

2. Push to GitHub:
   ```bash
   # Create a new repository on GitHub first, then:
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud

1. **Sign up/Login** to [Streamlit Cloud](https://streamlit.io/cloud)

2. **Click "New app"**

3. **Configure deployment**:
   - Repository: Select your GitHub repository
   - Branch: `main`
   - Main file path: `AI_UseCase/app.py`

4. **Add Secrets**:
   - Click "Advanced settings"
   - In the "Secrets" section, paste:
   ```toml
   GROQ_API_KEY = "your-groq-api-key-here"
   GROQ_MODEL = "llama-3.1-70b-versatile"
   ```

5. **Click "Deploy"**

6. **Access your deployed app** at: `https://YOUR_APP_NAME.streamlit.app`

## 🎯 Usage

1. Navigate to the **Chat** page using the sidebar
2. Type your message in the chat input
3. The AI will respond based on your query
4. Use the "Clear Chat History" button to start a new conversation

## 🔧 Configuration

### Available Models

**Groq (Fast & Free)**:
- `llama-3.1-70b-versatile` - Recommended for general use
- `llama-3.1-8b-instant` - Ultra-fast responses
- `mixtral-8x7b-32768` - Large context window

**OpenAI**:
- `gpt-4o` - Most capable model
- `gpt-4o-mini` - Cost-effective
- `gpt-3.5-turbo` - Fast and affordable

**Google Gemini**:
- `gemini-1.5-pro` - Most capable
- `gemini-1.5-flash` - Fast and efficient

### System Prompts

Customize the AI's behavior by modifying the system prompt in `app.py`:
```python
system_prompt = "You are a helpful assistant..."
```

## 📁 Project Structure

```
AI_UseCase/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .streamlit/
│   ├── config.toml        # Streamlit configuration
│   └── secrets.toml       # API keys (not in git)
├── config/
│   └── config.py          # Configuration settings
├── models/
│   ├── llm.py            # LLM initialization
│   └── embeddings.py     # Embeddings (if needed)
└── utils/                 # Utility functions
```

## 🐛 Troubleshooting

### API Key Issues
- Verify your API key is valid
- Check if you have sufficient credits
- Ensure the key is properly formatted in secrets.toml

### Model Not Found
- Check the provider's documentation for correct model names
- Some models may require special access or waitlist approval

### Connection Errors
- Verify your internet connection
- Check if the API service is operational
- Review firewall settings if deployed internally

## 🔐 Security Notes

- Never commit `.streamlit/secrets.toml` to version control
- Use environment variables for production deployments
- Rotate API keys regularly
- Monitor API usage to prevent unexpected costs

## 📊 Performance

- **Groq**: Ultra-fast inference (recommended for production)
- **OpenAI**: High-quality responses, moderate speed
- **Gemini**: Good balance of speed and capability

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📝 License

This project is developed for NeoStats AI Engineer Use Case.

## 📞 Support

For questions or issues:
- Check the Instructions page in the app
- Review provider documentation
- Open an issue on GitHub

---

**Built with ❤️ using Streamlit and LangChain**

