"""
Document processing utilities for RAG
Handles PDF, DOCX, and TXT file processing
"""

import os
import sys
from typing import List
from io import BytesIO
from langchain_core.documents import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))


def process_pdf(file_content: bytes, filename: str) -> List[Document]:
    """
    Process PDF file and extract text
    
    Args:
        file_content: PDF file content as bytes
        filename: Name of the file
        
    Returns:
        List of Document objects
    """
    try:
        from pypdf import PdfReader
        
        pdf_file = BytesIO(file_content)
        pdf_reader = PdfReader(pdf_file)
        
        documents = []
        for page_num, page in enumerate(pdf_reader.pages):
            text = page.extract_text()
            if text.strip():
                doc = Document(
                    page_content=text,
                    metadata={
                        "source": filename,
                        "page": page_num + 1,
                        "file_type": "pdf"
                    }
                )
                documents.append(doc)
        
        return documents
    except Exception as e:
        raise RuntimeError(f"Failed to process PDF: {str(e)}")


def process_docx(file_content: bytes, filename: str) -> List[Document]:
    """
    Process DOCX file and extract text
    
    Args:
        file_content: DOCX file content as bytes
        filename: Name of the file
        
    Returns:
        List of Document objects
    """
    try:
        from docx import Document as DocxDocument
        
        docx_file = BytesIO(file_content)
        doc = DocxDocument(docx_file)
        
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs if paragraph.text.strip()])
        
        if text.strip():
            return [Document(
                page_content=text,
                metadata={
                    "source": filename,
                    "file_type": "docx"
                }
            )]
        return []
    except Exception as e:
        raise RuntimeError(f"Failed to process DOCX: {str(e)}")


def process_txt(file_content: bytes, filename: str) -> List[Document]:
    """
    Process TXT file and extract text
    
    Args:
        file_content: TXT file content as bytes
        filename: Name of the file
        
    Returns:
        List of Document objects
    """
    try:
        text = file_content.decode('utf-8')
        
        if text.strip():
            return [Document(
                page_content=text,
                metadata={
                    "source": filename,
                    "file_type": "txt"
                }
            )]
        return []
    except Exception as e:
        raise RuntimeError(f"Failed to process TXT: {str(e)}")


def process_uploaded_file(file_content: bytes, filename: str) -> List[Document]:
    """
    Process uploaded file based on extension
    
    Args:
        file_content: File content as bytes
        filename: Name of the file
        
    Returns:
        List of Document objects
    """
    try:
        file_extension = filename.lower().split('.')[-1]
        
        if file_extension == 'pdf':
            return process_pdf(file_content, filename)
        elif file_extension == 'docx':
            return process_docx(file_content, filename)
        elif file_extension == 'txt':
            return process_txt(file_content, filename)
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")
    except Exception as e:
        raise RuntimeError(f"Failed to process file: {str(e)}")


def split_documents(documents: List[Document], chunk_size: int = 1000, chunk_overlap: int = 200) -> List[Document]:
    """
    Split documents into smaller chunks
    
    Args:
        documents: List of Document objects
        chunk_size: Size of each chunk
        chunk_overlap: Overlap between chunks
        
    Returns:
        List of split Document objects
    """
    try:
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        split_docs = text_splitter.split_documents(documents)
        return split_docs
    except Exception as e:
        raise RuntimeError(f"Failed to split documents: {str(e)}")


def process_and_split_file(file_content: bytes, filename: str, 
                           chunk_size: int = 1000, chunk_overlap: int = 200) -> List[Document]:
    """
    Process and split file in one go
    
    Args:
        file_content: File content as bytes
        filename: Name of the file
        chunk_size: Size of each chunk
        chunk_overlap: Overlap between chunks
        
    Returns:
        List of split Document objects
    """
    try:
        documents = process_uploaded_file(file_content, filename)
        split_docs = split_documents(documents, chunk_size, chunk_overlap)
        return split_docs
    except Exception as e:
        raise RuntimeError(f"Failed to process and split file: {str(e)}")

