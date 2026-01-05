#!/usr/bin/env python3
"""
Main entry point for RAG Evaluation Framework.

Demonstrates enterprise-grade evaluation with hard pass/fail decisions.
"""

import sys
import os
import argparse
from pathlib import Path

# Add parent directory to path for shared modules
sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent))

from shared.utils.logging import setup_logging
from shared.utils.config import load_config
from shared.evaluation.evaluator import Evaluator
from src.enhanced_evaluator import EnhancedEvaluator

# Setup logging
logger = setup_logging(level="INFO")

# Load config
config = load_config("config.yaml")


def load_evaluation_prompt() -> str:
    """Load evaluation prompt from file."""
    prompt_path = Path(__file__).parent / "evaluation_prompt.txt"
    with open(prompt_path, 'r') as f:
        return f.read()


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(description="RAG Evaluation Framework")
    parser.add_argument(
        "--test",
        action="store_true",
        help="Run test cases"
    )
    parser.add_argument(
        "--example",
        action="store_true",
        help="Run example evaluation"
    )
    
    args = parser.parse_args()
    
    logger.info("Starting RAG Evaluation Framework...")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  OPENAI_API_KEY environment variable not set")
        print("Set it with: export OPENAI_API_KEY='your-key-here'")
        sys.exit(1)
    
    # Initialize evaluator
    eval_config = config.get("evaluation", {})
    base_evaluator = Evaluator(
        model=eval_config.get("model", "gpt-4-turbo-preview"),
        api_key=api_key,
        thresholds=eval_config.get("thresholds", {
            "correctness": 0.8,
            "relevance": 0.8,
            "recall": 0.7,
            "evidence_quality": 0.75
        })
    )
    
    enhanced_evaluator = EnhancedEvaluator(
        evaluator=base_evaluator,
        strict_mode=eval_config.get("strict_mode", True)
    )
    
    evaluation_prompt = load_evaluation_prompt()
    
    if args.test:
        # Run test cases
        from tests.test_evaluator import (
            test_correct_answer,
            test_hallucinated_answer,
            test_partial_coverage
        )
        
        print("Running test cases...")
        test_correct_answer()
        test_hallucinated_answer()
        test_partial_coverage()
        
    elif args.example:
        # Example evaluation
        question = "What happened on January 1st?"
        context = "On January 1st, 2024, the company was founded by John Smith and Jane Doe."
        answer = "The company was founded on January 1st, 2024 by John Smith and Jane Doe."
        
        logger.info("Running example evaluation...")
        report = enhanced_evaluator.evaluate(
            question=question,
            context=context,
            answer=answer,
            evaluation_prompt=evaluation_prompt
        )
        
        print("\n" + "="*80)
        print("Example Evaluation")
        print("="*80)
        print(f"\nQuestion: {question}")
        print(f"Context: {context}")
        print(f"Answer: {answer}")
        print(f"\n{report}")
        print("\nFull Report:")
        import json
        print(json.dumps(report.to_dict(), indent=2))
        
    else:
        print("RAG Evaluation Framework - Ready")
        print("\nUsage:")
        print("  python run.py --test     # Run test cases")
        print("  python run.py --example  # Run example evaluation")
        print("\nMake sure OPENAI_API_KEY is set in your environment.")


if __name__ == "__main__":
    main()

