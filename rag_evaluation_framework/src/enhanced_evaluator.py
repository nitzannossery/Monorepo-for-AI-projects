"""
Enhanced evaluator with hard pass/fail decisions and EvaluationReport object.

This module provides an enterprise-grade evaluation wrapper that enforces
strict pass/fail decisions with no partial success states.
"""

import sys
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, field

# Add shared modules to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.evaluation.evaluator import Evaluator, EvaluationResult, EvaluationStatus


@dataclass
class EvaluationReport:
    """
    Enterprise-grade evaluation report with hard pass/fail decision.
    
    This report provides a definitive pass/fail decision with no ambiguity.
    Partial success is treated as failure.
    """
    passed: bool
    evaluation_result: EvaluationResult
    failure_reasons: list[str] = field(default_factory=list)
    threshold_violations: Dict[str, float] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "passed": self.passed,
            "status": "PASS" if self.passed else "FAIL",
            "evaluation": self.evaluation_result.to_dict(),
            "failure_reasons": self.failure_reasons,
            "threshold_violations": self.threshold_violations
        }
    
    def __str__(self) -> str:
        """Human-readable string representation."""
        status = "✅ PASS" if self.passed else "❌ FAIL"
        result = f"{status}\n"
        result += f"Scores: {self.evaluation_result.scores}\n"
        if self.evaluation_result.hallucination_detected:
            result += "⚠️  HALLUCINATION DETECTED\n"
        if self.failure_reasons:
            result += f"Failure Reasons: {', '.join(self.failure_reasons)}\n"
        if self.threshold_violations:
            result += f"Threshold Violations: {self.threshold_violations}\n"
        return result


class EnhancedEvaluator:
    """
    Enhanced evaluator with hard pass/fail decisions.
    
    This evaluator wraps the shared Evaluator and enforces strict pass/fail
    logic with no partial success states. It's designed for production use
    where binary decisions are required.
    """
    
    def __init__(
        self,
        evaluator: Evaluator,
        strict_mode: bool = True,
        require_all_thresholds: bool = True
    ):
        """
        Initialize enhanced evaluator.
        
        Args:
            evaluator: Base Evaluator instance from shared.evaluation
            strict_mode: If True, any hallucination causes failure
            require_all_thresholds: If True, all thresholds must pass (no partial success)
        """
        self.evaluator = evaluator
        self.strict_mode = strict_mode
        self.require_all_thresholds = require_all_thresholds
    
    def evaluate(
        self,
        question: str,
        context: str,
        answer: str,
        evaluation_prompt: str
    ) -> EvaluationReport:
        """
        Evaluate answer and return hard pass/fail report.
        
        Args:
            question: The question asked
            context: The context provided
            answer: The model's answer
            evaluation_prompt: The evaluation prompt template
            
        Returns:
            EvaluationReport with definitive pass/fail decision
        """
        # Run base evaluation
        eval_result = self.evaluator.evaluate(
            question=question,
            context=context,
            answer=answer,
            evaluation_prompt=evaluation_prompt,
            strict_mode=self.strict_mode
        )
        
        # Determine pass/fail with hard logic
        passed = True
        failure_reasons = []
        threshold_violations = {}
        
        # Check 1: Hallucination detection
        if eval_result.hallucination_detected:
            passed = False
            failure_reasons.append("Hallucination detected: Answer contains information not in context")
        
        # Check 2: Threshold violations
        for metric, threshold in self.evaluator.thresholds.items():
            if metric in eval_result.scores:
                score = eval_result.scores[metric]
                if score < threshold:
                    passed = False
                    threshold_violations[metric] = {
                        "score": score,
                        "threshold": threshold,
                        "violation": threshold - score
                    }
                    failure_reasons.append(
                        f"{metric} score {score:.2f} below threshold {threshold:.2f}"
                    )
        
        # Check 3: Evaluation status
        if eval_result.status == EvaluationStatus.FAIL:
            passed = False
            if not failure_reasons:  # Only add if no other reasons
                failure_reasons.append("Evaluation status: FAIL")
        
        # Hard pass/fail: No partial success
        if self.require_all_thresholds and not passed:
            # Even if some thresholds pass, failure in any means overall failure
            pass
        
        return EvaluationReport(
            passed=passed,
            evaluation_result=eval_result,
            failure_reasons=failure_reasons,
            threshold_violations=threshold_violations
        )
    
    def evaluate_batch(
        self,
        evaluations: list[Dict[str, str]],
        evaluation_prompt: str
    ) -> list[EvaluationReport]:
        """
        Evaluate multiple question-answer pairs.
        
        Args:
            evaluations: List of dicts with 'question', 'context', 'answer' keys
            evaluation_prompt: The evaluation prompt template
            
        Returns:
            List of EvaluationReport objects
        """
        reports = []
        for eval_item in evaluations:
            report = self.evaluate(
                question=eval_item["question"],
                context=eval_item["context"],
                answer=eval_item["answer"],
                evaluation_prompt=evaluation_prompt
            )
            reports.append(report)
        return reports

