"""
LLM-as-a-Judge evaluator with strict thresholds and JSON output.
"""

from typing import Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum
import json
import openai
from openai import OpenAI


class EvaluationStatus(Enum):
    """Evaluation status."""
    PASS = "pass"
    FAIL = "fail"


@dataclass
class EvaluationResult:
    """Structured evaluation result."""
    status: EvaluationStatus
    scores: Dict[str, float]
    hallucination_detected: bool
    missing_coverage: list
    improvement_actions: list
    reasoning: str
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "status": self.status.value,
            "scores": self.scores,
            "hallucination_detected": self.hallucination_detected,
            "missing_coverage": self.missing_coverage,
            "improvement_actions": self.improvement_actions,
            "reasoning": self.reasoning
        }
    
    def passes_threshold(self, thresholds: Dict[str, float]) -> bool:
        """Check if all scores meet thresholds."""
        for metric, threshold in thresholds.items():
            if metric in self.scores:
                if self.scores[metric] < threshold:
                    return False
        return True


class Evaluator:
    """LLM-as-a-Judge evaluator."""
    
    def __init__(
        self,
        model: str = "gpt-4-turbo-preview",
        api_key: Optional[str] = None,
        thresholds: Dict[str, float] = None
    ):
        """
        Initialize evaluator.
        
        Args:
            model: OpenAI model to use for evaluation
            api_key: OpenAI API key (or use environment variable)
            thresholds: Default thresholds for metrics
        """
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.thresholds = thresholds or {
            "correctness": 0.8,
            "relevance": 0.8,
            "recall": 0.7,
            "evidence_quality": 0.75
        }
    
    def evaluate(
        self,
        question: str,
        context: str,
        answer: str,
        evaluation_prompt: str,
        strict_mode: bool = True
    ) -> EvaluationResult:
        """
        Evaluate an answer against context.
        
        Args:
            question: The question asked
            context: The context provided
            answer: The model's answer
            evaluation_prompt: The prompt template for evaluation
            strict_mode: If True, enforce no-hallucination policy
            
        Returns:
            EvaluationResult with scores and analysis
        """
        # Format prompt
        prompt = evaluation_prompt.format(
            question=question,
            context=context,
            answer=answer
        )
        
        # Call LLM
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a strict evaluator. Return only valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.0,
            response_format={"type": "json_object"}
        )
        
        # Parse JSON response
        try:
            result_json = json.loads(response.choices[0].message.content)
        except json.JSONDecodeError:
            # Fallback if JSON parsing fails
            return EvaluationResult(
                status=EvaluationStatus.FAIL,
                scores={},
                hallucination_detected=True,
                missing_coverage=[],
                improvement_actions=["Failed to parse evaluation JSON"],
                reasoning="JSON parsing error"
            )
        
        # Extract scores
        scores = {
            "correctness": result_json.get("correctness", 0.0),
            "relevance": result_json.get("relevance", 0.0),
            "recall": result_json.get("recall", 0.0),
            "evidence_quality": result_json.get("evidence_quality", 0.0)
        }
        
        # Check thresholds
        passes = self.passes_threshold(scores)
        status = EvaluationStatus.PASS if passes else EvaluationStatus.FAIL
        
        # Check hallucination
        hallucination = result_json.get("hallucination_detected", False)
        if strict_mode and hallucination:
            status = EvaluationStatus.FAIL
        
        return EvaluationResult(
            status=status,
            scores=scores,
            hallucination_detected=hallucination,
            missing_coverage=result_json.get("missing_coverage", []),
            improvement_actions=result_json.get("improvement_actions", []),
            reasoning=result_json.get("reasoning", "")
        )
    
    def passes_threshold(self, scores: Dict[str, float]) -> bool:
        """Check if scores meet thresholds."""
        for metric, threshold in self.thresholds.items():
            if metric in scores:
                if scores[metric] < threshold:
                    return False
        return True

