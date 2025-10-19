import os
import sys
from langchain_groq import ChatGroq
import streamlit as st
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))


def get_chatgroq_model():
    """Initialize and return the Groq chat model"""
    try:
        # Try to get API key from Streamlit secrets first, then environment variables
        api_key = st.secrets.get("GROQ_API_KEY", os.getenv("GROQ_API_KEY", ""))
        model_name = st.secrets.get("GROQ_MODEL", os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile"))
        
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in secrets or environment variables")
        
        # Initialize the Groq chat model with the API key
        groq_model = ChatGroq(
            api_key=api_key,
            model=model_name,
        )
        return groq_model
    except Exception as e:
        raise RuntimeError(f"Failed to initialize Groq model: {str(e)}")