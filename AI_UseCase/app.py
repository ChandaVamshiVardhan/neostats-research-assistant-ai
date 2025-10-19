import streamlit as st
import os
import sys
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from models.llm import get_chatgroq_model
from models.embeddings import get_embeddings_model
from utils.document_processor import process_and_split_file
from utils.web_search import search_web, format_search_results, should_search_web
from utils.rag_utils import format_retrieved_context, create_rag_prompt


# Define use case: Research Assistant Chatbot
USE_CASE_TITLE = "🎓 Research Assistant AI"
USE_CASE_DESCRIPTION = """
**AI-Powered Research Assistant for Academic & Professional Research**

This intelligent chatbot helps researchers, students, and professionals by:
- 📚 Analyzing uploaded research papers, documents, and articles
- 🔍 Retrieving relevant information from your knowledge base
- 🌐 Searching the web for latest research and information
- 💡 Providing both quick summaries and detailed explanations
- 🎯 Contextual responses based on your documents and real-time data
"""


def initialize_session_state():
    """Initialize session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "embeddings_manager" not in st.session_state:
        st.session_state.embeddings_manager = None
    
    if "documents_loaded" not in st.session_state:
        st.session_state.documents_loaded = False
    
    if "uploaded_files_names" not in st.session_state:
        st.session_state.uploaded_files_names = []
    
    if "response_mode" not in st.session_state:
        st.session_state.response_mode = "detailed"
    
    if "web_search_enabled" not in st.session_state:
        st.session_state.web_search_enabled = True


def get_chat_response(chat_model, messages, system_prompt, response_mode="detailed"):
    """Get response from the chat model with RAG and web search"""
    try:
        # Get the latest user message
        latest_query = messages[-1]["content"] if messages else ""
        
        # Initialize context
        context = ""
        
        # RAG: Search in uploaded documents
        if st.session_state.embeddings_manager and st.session_state.documents_loaded:
            try:
                retrieved_docs = st.session_state.embeddings_manager.similarity_search(latest_query, k=3)
                if retrieved_docs:
                    doc_context = format_retrieved_context(retrieved_docs)
                    context += doc_context + "\n\n"
            except Exception as e:
                st.warning(f"Document search error: {str(e)}")
        
        # Web Search: Check if we need current information
        if st.session_state.web_search_enabled and should_search_web(latest_query):
            try:
                search_results = search_web(latest_query, max_results=3)
                if search_results:
                    web_context = "🌐 **Latest information from the web:**\n\n"
                    for result in search_results:
                        web_context += f"- {result['title']}: {result['snippet']}\n"
                    context += web_context + "\n\n"
            except Exception as e:
                st.warning(f"Web search error: {str(e)}")
        
        # Create prompt with context and response mode
        if context:
            enhanced_query = create_rag_prompt(latest_query, context, response_mode)
        else:
            mode_instruction = "Provide a concise, brief answer (2-3 sentences)." if response_mode == "concise" else "Provide a detailed, comprehensive answer."
            enhanced_query = f"{latest_query}\n\nInstructions: {mode_instruction}"
        
        # Prepare messages for the model
        formatted_messages = [SystemMessage(content=system_prompt)]
        
        # Add conversation history (excluding the last message)
        for msg in messages[:-1]:
            if msg["role"] == "user":
                formatted_messages.append(HumanMessage(content=msg["content"]))
            else:
                formatted_messages.append(AIMessage(content=msg["content"]))
        
        # Add the enhanced query as the last message
        formatted_messages.append(HumanMessage(content=enhanced_query))
        
        # Get response from model
        response = chat_model.invoke(formatted_messages)
        return response.content
    
    except Exception as e:
        return f"Error getting response: {str(e)}"


def handle_file_upload(uploaded_files):
    """Handle document upload and processing"""
    try:
        if not uploaded_files:
            return
        
        with st.spinner("Processing documents..."):
            # Initialize embeddings manager if not exists
            if st.session_state.embeddings_manager is None:
                st.session_state.embeddings_manager = get_embeddings_model()
            
            all_documents = []
            
            for uploaded_file in uploaded_files:
                file_content = uploaded_file.read()
                filename = uploaded_file.name
                
                # Process and split the file
                documents = process_and_split_file(file_content, filename)
                all_documents.extend(documents)
                
                if filename not in st.session_state.uploaded_files_names:
                    st.session_state.uploaded_files_names.append(filename)
            
            # Add documents to vector store
            if all_documents:
                st.session_state.embeddings_manager.add_documents(all_documents)
                st.session_state.documents_loaded = True
                st.success(f"✅ Processed {len(all_documents)} document chunks from {len(uploaded_files)} files!")
            
    except Exception as e:
        st.error(f"Error processing files: {str(e)}")


def instructions_page():
    """Instructions and use case page"""
    st.title(USE_CASE_TITLE)
    st.markdown(USE_CASE_DESCRIPTION)
    
    st.markdown("---")
    
    st.markdown("""
    ## 🚀 How to Use
    
    ### 1. Upload Documents (Optional)
    - Go to the **Research Chat** page
    - Upload PDF, DOCX, or TXT files
    - The AI will index and learn from your documents
    
    ### 2. Configure Settings
    - **Response Mode**: Choose between Concise (quick) or Detailed (comprehensive)
    - **Web Search**: Enable to get latest information from the internet
    
    ### 3. Start Chatting
    - Ask questions about your documents
    - Request summaries or detailed explanations
    - Query about recent events (web search will activate automatically)
    
    ## ✨ Key Features
    
    ### 📚 RAG (Retrieval-Augmented Generation)
    - Upload research papers, articles, or documents
    - AI searches your documents for relevant information
    - Responses include context from your uploaded files
    
    ### 🌐 Live Web Search
    - Automatically searches the web for current information
    - Triggered by keywords like "latest", "recent", "current", "today"
    - Provides up-to-date facts and news
    
    ### 🎯 Response Modes
    - **Concise**: Short, summarized answers (2-3 sentences)
    - **Detailed**: Comprehensive explanations with context
    
    ## 📝 Example Use Cases
    
    1. **Literature Review**
       - Upload research papers
       - Ask: "Summarize the main findings across these papers"
    
    2. **Current Research**
       - Enable web search
       - Ask: "What are the latest developments in quantum computing?"
    
    3. **Document Analysis**
       - Upload meeting notes or reports
       - Ask: "What are the key action items mentioned?"
    
    4. **Mixed Mode Research**
       - Upload background materials
       - Ask: "Compare these findings with recent industry trends"
       - AI will use both your documents and web search
    
    ## 🔧 Technical Stack
    
    - **LLM**: Groq (ultra-fast inference)
    - **Embeddings**: Sentence Transformers
    - **Vector Store**: FAISS
    - **Web Search**: DuckDuckGo
    - **Framework**: LangChain + Streamlit
    
    ## 💡 Tips
    
    - Upload multiple documents for richer context
    - Use specific questions for better results
    - Toggle response mode based on your needs
    - Web search works best for time-sensitive queries
    
    ## 🎓 Perfect For
    
    - 📖 Students writing research papers
    - 🔬 Researchers conducting literature reviews
    - 💼 Professionals analyzing reports
    - 📊 Data analysts gathering insights
    - ✍️ Writers researching topics
    
    ---
    
    Ready to start? Navigate to the **Research Chat** page! 
    """)


def chat_page():
    """Main chat interface page"""
    st.title(f"{USE_CASE_TITLE} - Chat")
    
    # Sidebar for document upload and settings
    with st.sidebar:
        st.subheader("📤 Upload Documents")
        uploaded_files = st.file_uploader(
            "Upload research papers, documents, or articles",
            type=['pdf', 'docx', 'txt'],
            accept_multiple_files=True,
            help="Supported formats: PDF, DOCX, TXT"
        )
        
        if uploaded_files:
            if st.button("📚 Process Documents", use_container_width=True):
                handle_file_upload(uploaded_files)
        
        if st.session_state.uploaded_files_names:
            st.success(f"✅ {len(st.session_state.uploaded_files_names)} files loaded")
            with st.expander("View loaded files"):
                for filename in st.session_state.uploaded_files_names:
                    st.text(f"• {filename}")
        
        st.markdown("---")
        
        # Response Mode Toggle
        st.subheader("⚙️ Settings")
        response_mode = st.radio(
            "**Response Mode**",
            options=["concise", "detailed"],
            format_func=lambda x: "🎯 Concise (Quick)" if x == "concise" else "📖 Detailed (Comprehensive)",
            help="Choose how detailed you want the responses"
        )
        st.session_state.response_mode = response_mode
        
        # Web Search Toggle
        web_search = st.toggle(
            "🌐 Enable Web Search",
            value=st.session_state.web_search_enabled,
            help="Search the web for current information when needed"
        )
        st.session_state.web_search_enabled = web_search
        
        st.markdown("---")
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
        
        # Clear documents button
        if st.session_state.documents_loaded:
            if st.button("🗂️ Clear Documents", use_container_width=True):
                st.session_state.embeddings_manager = None
                st.session_state.documents_loaded = False
                st.session_state.uploaded_files_names = []
                st.rerun()
    
    # Get chat model
    try:
        chat_model = get_chatgroq_model()
    except Exception as e:
        st.error(f"⚠️ Error initializing chat model: {str(e)}")
        st.info("Please check your API key configuration in the app settings or .streamlit/secrets.toml")
        return
    
    # System prompt for research assistant
    system_prompt = """You are an intelligent Research Assistant AI designed to help with academic and professional research.

Your capabilities:
1. Analyze and synthesize information from uploaded documents
2. Search for current information on the web when needed
3. Provide both concise summaries and detailed explanations
4. Cite sources and reference materials appropriately
5. Help with literature reviews, data analysis, and research insights

Guidelines:
- When citing documents, mention the source name
- Distinguish between information from documents vs. your knowledge vs. web search
- Be accurate and scholarly in your responses
- If you're unsure, acknowledge limitations
- Adapt your response length based on the user's chosen mode"""
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me anything about your research..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate and display bot response
        with st.chat_message("assistant"):
            with st.spinner("Researching..."):
                response = get_chat_response(
                    chat_model, 
                    st.session_state.messages, 
                    system_prompt,
                    st.session_state.response_mode
                )
                st.markdown(response)
        
        # Add bot response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})


def main():
    st.set_page_config(
        page_title="Research Assistant AI",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Navigation
    with st.sidebar:
        st.title("📚 Navigation")
        page = st.radio(
            "Go to:",
            ["Research Chat", "How to Use"],
            index=0
        )
    
    # Route to appropriate page
    if page == "How to Use":
        instructions_page()
    elif page == "Research Chat":
        chat_page()


if __name__ == "__main__":
    main()
