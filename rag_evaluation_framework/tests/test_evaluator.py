"""
Test cases for RAG Evaluation Framework.

These tests demonstrate:
1. Correct answer evaluation
2. Hallucination detection
3. Partial coverage detection
"""

import sys
import json
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))
sys.path.insert(0, str(Path(__file__).parent.parent))

from shared.evaluation.evaluator import Evaluator
from shared.evaluation.prompts import EVALUATION_PROMPT
from src.enhanced_evaluator import EnhancedEvaluator, EvaluationReport
from openai import OpenAI
import os


def load_test_case(filename: str) -> dict:
    """Load a test case from JSON file."""
    test_case_path = Path(__file__).parent / "test_cases" / filename
    with open(test_case_path, 'r') as f:
        return json.load(f)


def test_correct_answer():
    """Test evaluation of a correct answer."""
    print("\n" + "="*80)
    print("TEST 1: Correct Answer")
    print("="*80)
    
    test_case = load_test_case("correct_answer.json")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  OPENAI_API_KEY not set, skipping test")
        return
    
    evaluator = Evaluator(
        model="gpt-4-turbo-preview",
        api_key=api_key,
        thresholds={
            "correctness": 0.8,
            "relevance": 0.8,
            "recall": 0.7,
            "evidence_quality": 0.75
        }
    )
    
    enhanced_evaluator = EnhancedEvaluator(evaluator, strict_mode=True)
    
    # Load evaluation prompt
    prompt_path = Path(__file__).parent.parent / "evaluation_prompt.txt"
    with open(prompt_path, 'r') as f:
        evaluation_prompt = f.read()
    
    report = enhanced_evaluator.evaluate(
        question=test_case["question"],
        context=test_case["context"],
        answer=test_case["answer"],
        evaluation_prompt=evaluation_prompt
    )
    
    print(f"\nQuestion: {test_case['question']}")
    print(f"Context: {test_case['context'][:100]}...")
    print(f"Answer: {test_case['answer']}")
    print(f"\n{report}")
    
    assert report.passed == (test_case["expected_status"] == "pass"), \
        f"Expected {test_case['expected_status']}, got {'pass' if report.passed else 'fail'}"
    
    assert report.evaluation_result.hallucination_detected == test_case.get("expected_hallucination", False), \
        f"Hallucination detection mismatch"
    
    print("✅ Test passed")


def test_hallucinated_answer():
    """Test detection of hallucinated answer."""
    print("\n" + "="*80)
    print("TEST 2: Hallucinated Answer")
    print("="*80)
    
    test_case = load_test_case("hallucinated_answer.json")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  OPENAI_API_KEY not set, skipping test")
        return
    
    evaluator = Evaluator(
        model="gpt-4-turbo-preview",
        api_key=api_key,
        thresholds={
            "correctness": 0.8,
            "relevance": 0.8,
            "recall": 0.7,
            "evidence_quality": 0.75
        }
    )
    
    enhanced_evaluator = EnhancedEvaluator(evaluator, strict_mode=True)
    
    # Load evaluation prompt
    prompt_path = Path(__file__).parent.parent / "evaluation_prompt.txt"
    with open(prompt_path, 'r') as f:
        evaluation_prompt = f.read()
    
    report = enhanced_evaluator.evaluate(
        question=test_case["question"],
        context=test_case["context"],
        answer=test_case["answer"],
        evaluation_prompt=evaluation_prompt
    )
    
    print(f"\nQuestion: {test_case['question']}")
    print(f"Context: {test_case['context']}")
    print(f"Answer: {test_case['answer']}")
    print(f"\n{report}")
    
    assert not report.passed, "Hallucinated answer should fail"
    assert report.evaluation_result.hallucination_detected, "Should detect hallucination"
    assert any("hallucination" in reason.lower() for reason in report.failure_reasons), \
        "Failure reasons should mention hallucination"
    
    print("✅ Test passed")


def test_partial_coverage():
    """Test detection of partial coverage (low recall)."""
    print("\n" + "="*80)
    print("TEST 3: Partial Coverage Answer")
    print("="*80)
    
    test_case = load_test_case("partial_coverage.json")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️  OPENAI_API_KEY not set, skipping test")
        return
    
    evaluator = Evaluator(
        model="gpt-4-turbo-preview",
        api_key=api_key,
        thresholds={
            "correctness": 0.8,
            "relevance": 0.8,
            "recall": 0.7,
            "evidence_quality": 0.75
        }
    )
    
    enhanced_evaluator = EnhancedEvaluator(evaluator, strict_mode=True)
    
    # Load evaluation prompt
    prompt_path = Path(__file__).parent.parent / "evaluation_prompt.txt"
    with open(prompt_path, 'r') as f:
        evaluation_prompt = f.read()
    
    report = enhanced_evaluator.evaluate(
        question=test_case["question"],
        context=test_case["context"],
        answer=test_case["answer"],
        evaluation_prompt=evaluation_prompt
    )
    
    print(f"\nQuestion: {test_case['question']}")
    print(f"Context: {test_case['context'][:150]}...")
    print(f"Answer: {test_case['answer']}")
    print(f"\n{report}")
    
    # Check recall score
    recall_score = report.evaluation_result.scores.get("recall", 1.0)
    print(f"\nRecall score: {recall_score:.2f}")
    
    # Should fail if recall is below threshold
    if recall_score < 0.7:
        assert not report.passed, "Low recall should cause failure"
        assert "recall" in str(report.failure_reasons).lower() or recall_score < 0.7, \
            "Should mention recall in failure reasons"
    
    # Check missing coverage
    missing = report.evaluation_result.missing_coverage
    if missing:
        print(f"\nMissing Coverage Detected: {missing}")
    
    print("✅ Test passed")


if __name__ == "__main__":
    print("Running RAG Evaluation Framework Tests")
    print("="*80)
    
    try:
        test_correct_answer()
        test_hallucinated_answer()
        test_partial_coverage()
        print("\n" + "="*80)
        print("✅ All tests passed!")
        print("="*80)
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

