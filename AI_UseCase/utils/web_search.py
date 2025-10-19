"""
Web search utilities for live information retrieval
Uses DuckDuckGo search for real-time web results
"""

import os
import sys
from typing import List, Dict
from duckduckgo_search import DDGS

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))


def search_web(query: str, max_results: int = 3) -> List[Dict]:
    """
    Perform web search using DuckDuckGo
    
    Args:
        query: Search query
        max_results: Maximum number of results to return
        
    Returns:
        List of search results with title, snippet, and link
    """
    try:
        with DDGS() as ddgs:
            results = []
            for result in ddgs.text(query, max_results=max_results):
                results.append({
                    'title': result.get('title', ''),
                    'snippet': result.get('body', ''),
                    'link': result.get('href', '')
                })
            return results
    except Exception as e:
        print(f"Error during web search: {str(e)}")
        return []


def format_search_results(results: List[Dict]) -> str:
    """
    Format search results for display
    
    Args:
        results: List of search results
        
    Returns:
        Formatted string with search results
    """
    if not results:
        return "No search results found."
    
    formatted = "🌐 **Web Search Results:**\n\n"
    for i, result in enumerate(results, 1):
        formatted += f"**{i}. {result['title']}**\n"
        formatted += f"{result['snippet']}\n"
        formatted += f"🔗 {result['link']}\n\n"
    
    return formatted


def get_web_context(query: str, max_results: int = 3) -> str:
    """
    Get web context for a query as formatted text
    
    Args:
        query: Search query
        max_results: Maximum number of results
        
    Returns:
        Formatted context string
    """
    try:
        results = search_web(query, max_results)
        
        if not results:
            return ""
        
        context = "Based on recent web search:\n\n"
        for result in results:
            context += f"- {result['title']}: {result['snippet']}\n"
        
        return context
    except Exception as e:
        print(f"Error getting web context: {str(e)}")
        return ""


def should_search_web(query: str) -> bool:
    """
    Determine if web search should be triggered
    
    Args:
        query: User query
        
    Returns:
        Boolean indicating if web search should be performed
    """
    # Keywords that suggest need for current/live information
    web_keywords = [
        'latest', 'recent', 'current', 'today', 'now', 'news',
        'update', 'this year', '2024', '2025', 'trending',
        'what happened', 'breaking', 'live'
    ]
    
    query_lower = query.lower()
    return any(keyword in query_lower for keyword in web_keywords)

