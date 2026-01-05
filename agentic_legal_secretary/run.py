#!/usr/bin/env python3
"""
Main entry point for Agentic Legal Secretary.

This script demonstrates the full pipeline execution:
1. Initialize all agents and components
2. Load sample documents into the vector database
3. Process queries through the complete agentic pipeline
4. Display results with evaluation metrics
"""

import sys
import os
import argparse
from pathlib import Path
from typing import List, Dict, Any

# Add parent directory to path for shared modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from shared.utils.logging import setup_logging
from shared.utils.config import load_config
from shared.agents.base_agent import AgentResponse, AgentStatus
from shared.retrieval.retriever import Retriever
from shared.retrieval.chunker import TextChunker
from shared.retrieval.vector_store import ChromaVectorStore
from shared.evaluation.evaluator import Evaluator
from openai import OpenAI

# Import project agents
from src.agents import (
    RetrievalAgent,
    SummarizationAgent,
    PrecisionAgent,
    EvaluationAgent,
    LegalSecretaryManagerAgent
)

# Setup logging
logger = setup_logging(level="INFO")

# Load config
config = load_config("config.yaml")


def initialize_components(config: Dict[str, Any]) -> tuple:
    """
    Initialize all components: retriever, LLM client, evaluator, and agents.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        Tuple of (manager_agent, retriever) for document loading
    """
    logger.info("Initializing components...")
    
    # Initialize OpenAI client
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable not set")
    
    llm_client = OpenAI(api_key=api_key)
    llm_config = config.get("llm", {})
    model = llm_config.get("model", "gpt-4-turbo-preview")
    
    # Initialize retriever
    rag_config = config.get("rag", {})
    chunker = TextChunker(
        chunk_size=rag_config.get("chunk_size", 1000),
        chunk_overlap=rag_config.get("chunk_overlap", 200)
    )
    vector_store = ChromaVectorStore(
        collection_name=rag_config.get("collection_name", "legal_documents"),
        persist_directory=rag_config.get("persist_directory", "./data/vector_db")
    )
    retriever = Retriever(chunker=chunker, vector_store=vector_store)
    
    # Initialize agents
    agents_config = config.get("agents", {})
    eval_config = config.get("evaluation", {})
    
    retrieval_agent = RetrievalAgent(
        retriever=retriever,
        config=agents_config.get("retrieval", {})
    )
    
    summarization_agent = SummarizationAgent(
        llm_client=llm_client,
        config={**agents_config.get("summarization", {}), "model": model}
    )
    
    precision_agent = PrecisionAgent(
        llm_client=llm_client,
        config={**agents_config.get("precision", {}), "model": model}
    )
    
    evaluator = Evaluator(
        model=model,
        api_key=api_key,
        thresholds=eval_config
    )
    
    evaluation_agent = EvaluationAgent(
        evaluator=evaluator,
        config=agents_config.get("evaluation", {})
    )
    
    # Initialize manager agent
    manager_agent = LegalSecretaryManagerAgent(
        retrieval_agent=retrieval_agent,
        summarization_agent=summarization_agent,
        precision_agent=precision_agent,
        evaluation_agent=evaluation_agent,
        config={**agents_config.get("manager", {}), "max_retries": 1}
    )
    
    logger.info("All components initialized successfully")
    return manager_agent, retriever


def load_sample_documents(retriever: Retriever):
    """
    Load sample legal documents into the vector database.
    
    Args:
        retriever: Retriever instance for document indexing
    """
    logger.info("Loading sample documents...")
    
    sample_documents = [
        {
            "text": """
            Case: Smith v. Jones Corporation
            Date Filed: January 15, 2024
            Court: District Court of California
            
            Summary:
            Plaintiff John Smith filed a lawsuit against Jones Corporation alleging breach of contract.
            The contract was signed on March 1, 2023, for the delivery of 1000 units of product X.
            The contract specified delivery by June 30, 2023.
            
            Key Events:
            - March 1, 2023: Contract signed
            - June 30, 2023: Delivery deadline
            - July 15, 2023: Only 500 units delivered
            - August 1, 2023: Plaintiff sent demand letter
            - January 15, 2024: Lawsuit filed
            
            Parties:
            - Plaintiff: John Smith
            - Defendant: Jones Corporation
            
            Claims:
            - Breach of contract
            - Failure to deliver agreed quantity
            - Damages: $50,000
            
            Status: Case pending
            """,
            "metadata": {
                "case_name": "Smith v. Jones Corporation",
                "date_filed": "2024-01-15",
                "court": "District Court of California",
                "doc_type": "case_summary"
            }
        },
        {
            "text": """
            Contract Agreement: Service Agreement between ABC Legal Services and XYZ Corporation
            
            Effective Date: January 1, 2024
            Term: 12 months
            
            Parties:
            - Service Provider: ABC Legal Services
            - Client: XYZ Corporation
            
            Services:
            - Legal consultation: 40 hours/month
            - Document review: Up to 20 documents/month
            - Contract drafting: Up to 5 contracts/month
            
            Payment Terms:
            - Monthly retainer: $10,000
            - Additional services: $200/hour
            - Payment due: 15th of each month
            
            Termination:
            - Either party may terminate with 30 days written notice
            - Early termination fee: $5,000
            
            Key Dates:
            - January 1, 2024: Agreement effective
            - January 15, 2024: First payment due
            - December 31, 2024: Agreement expires
            """,
            "metadata": {
                "doc_type": "contract",
                "effective_date": "2024-01-01",
                "parties": ["ABC Legal Services", "XYZ Corporation"]
            }
        },
        {
            "text": """
            Court Decision: In re Estate of Robert Johnson
            
            Date: February 10, 2024
            Court: Probate Court of New York
            
            Background:
            Robert Johnson passed away on November 20, 2023, leaving an estate valued at $2.5 million.
            The will was dated September 15, 2023.
            
            Parties:
            - Decedent: Robert Johnson
            - Executor: Mary Johnson (daughter)
            - Beneficiaries: Mary Johnson (50%), John Johnson (30%), Sarah Johnson (20%)
            
            Decision:
            The court approved the will and appointed Mary Johnson as executor.
            The estate distribution will proceed according to the will.
            
            Timeline:
            - September 15, 2023: Will executed
            - November 20, 2023: Death of Robert Johnson
            - December 1, 2023: Will filed with probate court
            - February 10, 2024: Court decision issued
            
            Next Steps:
            - Estate valuation: 30 days
            - Distribution: 60 days after valuation
            """,
            "metadata": {
                "doc_type": "court_decision",
                "date": "2024-02-10",
                "court": "Probate Court of New York",
                "case": "In re Estate of Robert Johnson"
            }
        }
    ]
    
    documents = [doc["text"] for doc in sample_documents]
    metadatas = [doc["metadata"] for doc in sample_documents]
    
    retriever.add_documents(documents=documents, metadatas=metadatas)
    logger.info(f"Loaded {len(documents)} sample documents")


def process_query(manager_agent: LegalSecretaryManagerAgent, query: str):
    """
    Process a query through the full agentic pipeline.
    
    Args:
        manager_agent: Manager agent instance
        query: User query
    """
    logger.info(f"Processing query: {query}")
    print(f"\n{'='*80}")
    print(f"Query: {query}")
    print(f"{'='*80}\n")
    
    response = manager_agent.execute(task=query)
    
    # Display results
    if response.status == AgentStatus.SUCCESS:
        print("✅ SUCCESS")
        print(f"\nAnswer:\n{response.content}\n")
        
        # Display evaluation if available
        if "evaluation" in response.metadata:
            eval_data = response.metadata["evaluation"]
            print("Evaluation Results:")
            print(f"  Status: {eval_data['status']}")
            print(f"  Scores:")
            for metric, score in eval_data["scores"].items():
                print(f"    {metric}: {score:.2f}")
            print(f"  Hallucination Detected: {eval_data['hallucination_detected']}")
            if eval_data.get("missing_coverage"):
                print(f"  Missing Coverage: {eval_data['missing_coverage']}")
        
        # Display pipeline steps
        if "pipeline_steps" in response.metadata:
            print("\nPipeline Steps:")
            for step in response.metadata["pipeline_steps"]:
                print(f"  - {step['step']}: {step['status']}")
    else:
        print("❌ FAILURE")
        print(f"Error: {response.error}\n")
        if response.metadata.get("pipeline_steps"):
            print("Pipeline Steps:")
            for step in response.metadata["pipeline_steps"]:
                print(f"  - {step['step']}: {step['status']}")


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(description="Agentic Legal Secretary")
    parser.add_argument(
        "--query",
        type=str,
        help="Query to process"
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run demo queries"
    )
    
    args = parser.parse_args()
    
    logger.info("Starting Agentic Legal Secretary...")
    
    try:
        # Initialize components
        manager_agent, retriever = initialize_components(config)
        
        # Load sample documents
        load_sample_documents(retriever)
        
        if args.query:
            # Process single query
            process_query(manager_agent, args.query)
        elif args.demo:
            # Run demo queries
            demo_queries = [
                "Summarize the Smith v. Jones Corporation case",
                "Extract the timeline from the estate case",
                "What are the key facts in the contract agreement?",
                "Who are the parties in the Smith case?"
            ]
            
            for query in demo_queries:
                process_query(manager_agent, query)
                print("\n" + "-"*80 + "\n")
        else:
            print("Agentic Legal Secretary - Ready")
            print("\nUsage:")
            print("  python run.py --query 'Your question here'")
            print("  python run.py --demo  # Run demo queries")
            print("\nMake sure OPENAI_API_KEY is set in your environment.")
    
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

