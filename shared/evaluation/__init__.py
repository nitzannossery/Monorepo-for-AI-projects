"""
LLM evaluation framework with strict thresholds and hallucination detection.
"""

from .evaluator import Evaluator, EvaluationResult
from .prompts import EVALUATION_PROMPT

__all__ = ["Evaluator", "EvaluationResult", "EVALUATION_PROMPT"]

