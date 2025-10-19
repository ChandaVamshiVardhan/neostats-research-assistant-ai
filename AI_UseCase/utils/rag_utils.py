"""
RAG (Retrieval-Augmented Generation) utilities
Combines document retrieval with LLM generation
"""

import os
import sys
from typing import List, Optional, Dict
from langchain_core.documents import Document

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))


def format_retrieved_context(documents: List[Document]) -> str:
    """
    Format retrieved documents as context for LLM
    
    Args:
        documents: List of retrieved documents
        
    Returns:
        Formatted context string
    """
    if not documents:
        return ""
    
    context = "📚 **Relevant information from your documents:**\n\n"
    for i, doc in enumerate(documents, 1):
        source = doc.metadata.get('source', 'Unknown')
        page = doc.metadata.get('page', '')
        page_info = f" (Page {page})" if page else ""
        
        context += f"**Source {i}: {source}{page_info}**\n"
        context += f"{doc.page_content[:500]}...\n\n"
    
    return context


def create_rag_prompt(query: str, context: str, response_mode: str = "detailed") -> str:
    """
    Create prompt for RAG with context
    
    Args:
        query: User query
        context: Retrieved context
        response_mode: "concise" or "detailed"
        
    Returns:
        Formatted prompt string
    """
    if response_mode == "concise":
        mode_instruction = "Provide a concise, brief answer (2-3 sentences)."
    else:
        mode_instruction = "Provide a detailed, comprehensive answer with explanations."
    
    if context:
        prompt = f"""Based on the following context, answer the user's question.
        
Context:
{context}

Question: {query}

Instructions: {mode_instruction}
Use information from the context when relevant. If the context doesn't contain enough information, say so and provide your best answer based on your knowledge.

Answer:"""
    else:
        prompt = f"""Question: {query}

Instructions: {mode_instruction}

Answer:"""
    
    return prompt


def combine_contexts(doc_context: str, web_context: str) -> str:
    """
    Combine document and web search contexts
    
    Args:
        doc_context: Context from documents
        web_context: Context from web search
        
    Returns:
        Combined context string
    """
    combined = ""
    
    if doc_context:
        combined += doc_context + "\n\n"
    
    if web_context:
        combined += web_context + "\n\n"
    
    return combined


def get_rag_response_with_sources(query: str, retrieved_docs: List[Document], 
                                   llm_response: str) -> Dict[str, any]:
    """
    Package RAG response with sources
    
    Args:
        query: Original query
        retrieved_docs: Documents that were retrieved
        llm_response: Response from LLM
        
    Returns:
        Dictionary with response and sources
    """
    sources = []
    for doc in retrieved_docs:
        source_info = {
            'source': doc.metadata.get('source', 'Unknown'),
            'page': doc.metadata.get('page', ''),
            'snippet': doc.page_content[:200] + "..."
        }
        sources.append(source_info)
    
    return {
        'query': query,
        'response': llm_response,
        'sources': sources,
        'num_sources': len(sources)
    }

