"""
Configuration settings for the NeoStats AI ChatBot
"""

import os
from typing import Dict

# Application Settings
APP_NAME = "NeoStats AI ChatBot"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "Multi-provider AI chatbot using LangChain and Streamlit"

# Default LLM Models
DEFAULT_GROQ_MODEL = "llama-3.1-70b-versatile"
DEFAULT_OPENAI_MODEL = "gpt-4o-mini"
DEFAULT_GEMINI_MODEL = "gemini-1.5-flash"

# System Prompts
DEFAULT_SYSTEM_PROMPT = """You are a helpful, friendly, and knowledgeable AI assistant. 
You provide clear, accurate, and concise responses. You are here to help users with their questions 
and provide useful information."""

# Streamlit Configuration
STREAMLIT_CONFIG: Dict[str, Dict[str, any]] = {
    "page_config": {
        "page_title": "NeoStats AI ChatBot",
        "page_icon": "🤖",
        "layout": "wide",
        "initial_sidebar_state": "expanded"
    }
}

# API Configuration
API_TIMEOUT = 30  # seconds
MAX_RETRIES = 3

# Chat Configuration
MAX_HISTORY_LENGTH = 50  # Maximum number of messages to keep in history
ENABLE_CONVERSATION_HISTORY = True

# UI Configuration
THEME_PRIMARY_COLOR = "#FF4B4B"
THEME_BACKGROUND_COLOR = "#FFFFFF"
THEME_SECONDARY_BACKGROUND_COLOR = "#F0F2F6"
THEME_TEXT_COLOR = "#262730"

def get_api_key(provider: str) -> str:
    """
    Get API key for a specific provider
    
    Args:
        provider: Provider name (groq, openai, gemini)
        
    Returns:
        API key string or empty string if not found
    """
    try:
        import streamlit as st
        key_map = {
            "groq": "GROQ_API_KEY",
            "openai": "OPENAI_API_KEY",
            "gemini": "GOOGLE_API_KEY"
        }
        
        key_name = key_map.get(provider.lower())
        if not key_name:
            return ""
            
        # Try Streamlit secrets first, then environment variables
        return st.secrets.get(key_name, os.getenv(key_name, ""))
    except:
        return os.getenv(f"{provider.upper()}_API_KEY", "")

def get_model_name(provider: str) -> str:
    """
    Get model name for a specific provider
    
    Args:
        provider: Provider name (groq, openai, gemini)
        
    Returns:
        Model name string
    """
    try:
        import streamlit as st
        model_map = {
            "groq": ("GROQ_MODEL", DEFAULT_GROQ_MODEL),
            "openai": ("OPENAI_MODEL", DEFAULT_OPENAI_MODEL),
            "gemini": ("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)
        }
        
        model_key, default_model = model_map.get(provider.lower(), ("", ""))
        if not model_key:
            return default_model
            
        # Try Streamlit secrets first, then environment variables
        return st.secrets.get(model_key, os.getenv(model_key, default_model))
    except:
        model_defaults = {
            "groq": DEFAULT_GROQ_MODEL,
            "openai": DEFAULT_OPENAI_MODEL,
            "gemini": DEFAULT_GEMINI_MODEL
        }
        return model_defaults.get(provider.lower(), "")

