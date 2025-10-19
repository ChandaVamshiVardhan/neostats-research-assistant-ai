"""
Embeddings module for RAG (Retrieval-Augmented Generation)
Handles document embedding and vector search
"""

import os
import sys
from typing import List
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))


class EmbeddingsManager:
    """Manages embeddings and vector store for RAG"""
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Initialize embeddings manager
        
        Args:
            model_name: Name of the sentence transformer model to use
        """
        self.model_name = model_name
        self.embeddings = None
        self.vector_store = None
        self._initialize_embeddings()
    
    def _initialize_embeddings(self):
        """Initialize the embeddings model"""
        try:
            self.embeddings = HuggingFaceEmbeddings(
                model_name=self.model_name,
                model_kwargs={'device': 'cpu'},
                encode_kwargs={'normalize_embeddings': True}
            )
        except Exception as e:
            raise RuntimeError(f"Failed to initialize embeddings: {str(e)}")
    
    def create_vector_store(self, documents: List[Document]):
        """
        Create a vector store from documents
        
        Args:
            documents: List of LangChain Document objects
            
        Returns:
            FAISS vector store
        """
        try:
            if not documents:
                raise ValueError("No documents provided")
            
            self.vector_store = FAISS.from_documents(documents, self.embeddings)
            return self.vector_store
        except Exception as e:
            raise RuntimeError(f"Failed to create vector store: {str(e)}")
    
    def add_documents(self, documents: List[Document]):
        """
        Add documents to existing vector store
        
        Args:
            documents: List of LangChain Document objects
        """
        try:
            if self.vector_store is None:
                self.create_vector_store(documents)
            else:
                self.vector_store.add_documents(documents)
        except Exception as e:
            raise RuntimeError(f"Failed to add documents: {str(e)}")
    
    def similarity_search(self, query: str, k: int = 3) -> List[Document]:
        """
        Search for similar documents
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of similar documents
        """
        try:
            if self.vector_store is None:
                return []
            
            results = self.vector_store.similarity_search(query, k=k)
            return results
        except Exception as e:
            print(f"Error during similarity search: {str(e)}")
            return []
    
    def save_vector_store(self, path: str):
        """
        Save vector store to disk
        
        Args:
            path: Path to save the vector store
        """
        try:
            if self.vector_store is not None:
                self.vector_store.save_local(path)
        except Exception as e:
            raise RuntimeError(f"Failed to save vector store: {str(e)}")
    
    def load_vector_store(self, path: str):
        """
        Load vector store from disk
        
        Args:
            path: Path to load the vector store from
        """
        try:
            self.vector_store = FAISS.load_local(
                path, 
                self.embeddings,
                allow_dangerous_deserialization=True
            )
        except Exception as e:
            raise RuntimeError(f"Failed to load vector store: {str(e)}")


def get_embeddings_model():
    """
    Get the embeddings model instance
    
    Returns:
        EmbeddingsManager instance
    """
    try:
        return EmbeddingsManager()
    except Exception as e:
        raise RuntimeError(f"Failed to get embeddings model: {str(e)}")

