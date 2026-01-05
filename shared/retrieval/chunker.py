"""
Document chunking utilities for RAG systems.
"""

from typing import List, Dict, Any
from abc import ABC, abstractmethod


class DocumentChunker(ABC):
    """Base class for document chunking strategies."""
    
    @abstractmethod
    def chunk(self, document: str, metadata: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Chunk a document into smaller pieces.
        
        Args:
            document: The document text to chunk
            metadata: Optional metadata to attach to chunks
            
        Returns:
            List of chunk dictionaries with 'text' and 'metadata' keys
        """
        pass


class TextChunker(DocumentChunker):
    """Simple text-based chunking with overlap."""
    
    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        separators: List[str] = None
    ):
        """
        Initialize text chunker.
        
        Args:
            chunk_size: Maximum characters per chunk
            chunk_overlap: Characters to overlap between chunks
            separators: List of separators to prefer when splitting
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.separators = separators or ["\n\n", "\n", ". ", " "]
    
    def chunk(self, document: str, metadata: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Chunk document using configured strategy."""
        metadata = metadata or {}
        chunks = []
        
        # Simple implementation - can be enhanced with recursive splitting
        if len(document) <= self.chunk_size:
            return [{"text": document, "metadata": {**metadata, "chunk_index": 0}}]
        
        start = 0
        chunk_index = 0
        
        while start < len(document):
            end = start + self.chunk_size
            
            # Try to break at a separator
            if end < len(document):
                for sep in self.separators:
                    last_sep = document.rfind(sep, start, end)
                    if last_sep != -1:
                        end = last_sep + len(sep)
                        break
            
            chunk_text = document[start:end].strip()
            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "metadata": {
                        **metadata,
                        "chunk_index": chunk_index,
                        "start_char": start,
                        "end_char": end
                    }
                })
                chunk_index += 1
            
            start = end - self.chunk_overlap
        
        return chunks

