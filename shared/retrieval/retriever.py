"""
High-level retriever combining chunking and vector search.
"""

from typing import List, Dict, Any
from .chunker import DocumentChunker, TextChunker
from .vector_store import VectorStore, ChromaVectorStore


class Retriever:
    """High-level retriever for RAG systems."""
    
    def __init__(
        self,
        chunker: DocumentChunker = None,
        vector_store: VectorStore = None,
        collection_name: str = "documents"
    ):
        """
        Initialize retriever.
        
        Args:
            chunker: Document chunker instance
            vector_store: Vector store instance
            collection_name: Collection name for vector store
        """
        self.chunker = chunker or TextChunker()
        self.vector_store = vector_store or ChromaVectorStore(collection_name=collection_name)
    
    def add_documents(
        self,
        documents: List[str],
        metadatas: List[Dict[str, Any]] = None
    ):
        """
        Add documents to the retriever (chunk and index).
        
        Args:
            documents: List of document texts
            metadatas: Optional list of metadata dicts
        """
        all_chunks = []
        all_metadatas = []
        all_ids = []
        
        for doc_idx, doc in enumerate(documents):
            doc_metadata = metadatas[doc_idx] if metadatas else {}
            chunks = self.chunker.chunk(doc, metadata={**doc_metadata, "doc_index": doc_idx})
            
            for chunk_idx, chunk in enumerate(chunks):
                chunk_id = f"doc_{doc_idx}_chunk_{chunk_idx}"
                all_chunks.append(chunk["text"])
                all_metadatas.append(chunk["metadata"])
                all_ids.append(chunk_id)
        
        self.vector_store.add_documents(
            texts=all_chunks,
            metadatas=all_metadatas,
            ids=all_ids
        )
    
    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        filter_metadata: Dict[str, Any] = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant chunks for a query.
        
        Args:
            query: Search query
            top_k: Number of results to return
            filter_metadata: Optional metadata filters
            
        Returns:
            List of retrieved chunks with text and metadata
        """
        return self.vector_store.search(query, top_k=top_k, filter_metadata=filter_metadata)

