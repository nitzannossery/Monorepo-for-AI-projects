"""
Production-grade workflow automation agents.

This module implements agents for AI-powered workflow orchestration:
- IntentAgent: Classifies user requests into workflow categories
- PlannerAgent: Converts intent into structured execution plan
- ExecutionAgent: Executes workflow steps (mocked or real)
- EvaluationAgent: Validates workflow output completeness
"""

import sys
import json
from pathlib import Path
from typing import Dict, Any, List, Optional

# Add shared modules to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.agents.base_agent import BaseAgent, AgentResponse, AgentStatus
from openai import OpenAI


class IntentAgent(BaseAgent):
    """
    Agent for intent classification.
    
    Classifies user requests into workflow categories (legal, finance, operations, other).
    Uses LLM for accurate classification with confidence scores.
    """
    
    def __init__(self, llm_client: OpenAI, config: Dict[str, Any] = None):
        super().__init__(name="IntentAgent", config=config)
        self.client = llm_client
        self.model = config.get("model", "gpt-4-turbo-preview")
        self.categories = config.get("categories", ["legal", "finance", "operations", "other"])
        self.confidence_threshold = config.get("confidence_threshold", 0.7)
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Classify user intent from request.
        
        Args:
            task: User request text
            context: Optional context (not typically used)
            
        Returns:
            AgentResponse with JSON containing 'intent' and 'confidence'
        """
        if not self.validate_input(task):
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="Invalid request input"
            )
        
        categories_str = ", ".join(self.categories)
        
        prompt = f"""Classify the following user request into one of these categories: {categories_str}

Request: {task}

Return a JSON object with:
- "intent": one of {categories_str}
- "confidence": float between 0.0 and 1.0
- "reasoning": brief explanation of classification

JSON:"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an intent classification system. Return only valid JSON."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            
            result_json = response.choices[0].message.content
            
            # Parse and validate
            try:
                parsed = json.loads(result_json)
                intent = parsed.get("intent", "other")
                confidence = parsed.get("confidence", 0.0)
                
                # Validate intent is in allowed categories
                if intent not in self.categories:
                    intent = "other"
                
                # Check confidence threshold
                if confidence < self.confidence_threshold:
                    return AgentResponse(
                        status=AgentStatus.FAILURE,
                        content=result_json,
                        metadata={"intent": intent, "confidence": confidence},
                        error=f"Low confidence: {confidence} < {self.confidence_threshold}"
                    )
                
                return AgentResponse(
                    status=AgentStatus.SUCCESS,
                    content=result_json,
                    metadata={
                        "model": self.model,
                        "intent": intent,
                        "confidence": confidence,
                        "reasoning": parsed.get("reasoning", "")
                    }
                )
            except json.JSONDecodeError:
                return AgentResponse(
                    status=AgentStatus.FAILURE,
                    content="",
                    metadata={},
                    error="Failed to parse intent classification JSON"
                )
        except Exception as e:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error=f"Intent classification error: {str(e)}"
            )


class PlannerAgent(BaseAgent):
    """
    Agent for workflow planning.
    
    Converts classified intent into structured execution plan with specific steps.
    Plans are deterministic and executable.
    """
    
    def __init__(self, llm_client: OpenAI, config: Dict[str, Any] = None):
        super().__init__(name="PlannerAgent", config=config)
        self.client = llm_client
        self.model = config.get("model", "gpt-4-turbo-preview")
        self.max_steps = config.get("max_steps", 10)
        self.allow_parallel = config.get("allow_parallel", False)
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Plan workflow steps based on intent and task.
        
        Args:
            task: Original user request
            context: Must contain 'intent' from IntentAgent
            
        Returns:
            AgentResponse with JSON plan containing 'steps' array
        """
        context = context or {}
        intent = context.get("intent", "other")
        
        if not self.validate_input(task):
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="Invalid task input"
            )
        
        parallel_note = "Steps can be executed in parallel if independent." if self.allow_parallel else "Steps must be executed sequentially."
        
        prompt = f"""Plan workflow steps for the following task.

Intent Category: {intent}
Task: {task}

Create a structured execution plan with specific, actionable steps.
{parallel_note}

Return a JSON object with:
- "steps": array of step objects, each with:
  - "name": step identifier (e.g., "classify_document", "extract_data")
  - "action": what to do (e.g., "Classify document type", "Extract key dates")
  - "dependencies": array of step names this depends on (empty if none)
  - "expected_output": description of expected result

Maximum {self.max_steps} steps. Steps should be specific and executable.

JSON:"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a workflow planning system. Create structured, executable plans. Return only valid JSON."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            
            plan_json = response.choices[0].message.content
            
            # Validate plan structure
            try:
                parsed = json.loads(plan_json)
                steps = parsed.get("steps", [])
                
                if not steps:
                    return AgentResponse(
                        status=AgentStatus.FAILURE,
                        content="",
                        metadata={},
                        error="Plan contains no steps"
                    )
                
                if len(steps) > self.max_steps:
                    return AgentResponse(
                        status=AgentStatus.FAILURE,
                        content="",
                        metadata={},
                        error=f"Plan exceeds max steps: {len(steps)} > {self.max_steps}"
                    )
                
                return AgentResponse(
                    status=AgentStatus.SUCCESS,
                    content=plan_json,
                    metadata={
                        "model": self.model,
                        "intent": intent,
                        "step_count": len(steps),
                        "steps": steps
                    }
                )
            except json.JSONDecodeError:
                return AgentResponse(
                    status=AgentStatus.FAILURE,
                    content="",
                    metadata={},
                    error="Failed to parse plan JSON"
                )
        except Exception as e:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error=f"Planning error: {str(e)}"
            )


class ExecutionAgent(BaseAgent):
    """
    Agent for workflow step execution.
    
    Executes planned workflow steps. In mock mode, simulates execution.
    In production mode, executes real actions via workflow engine.
    """
    
    def __init__(self, workflow_engine, config: Dict[str, Any] = None):
        super().__init__(name="ExecutionAgent", config=config)
        self.workflow_engine = workflow_engine
        self.mock_mode = config.get("mock_mode", True)
        self.timeout_seconds = config.get("timeout_seconds", 300)
        self.retry_attempts = config.get("retry_attempts", 2)
    
    def _mock_execute_step(self, step: Dict[str, Any]) -> Dict[str, Any]:
        """Mock execution of a single step."""
        step_name = step.get("name", "unknown")
        action = step.get("action", "")
        
        # Simulate different step types
        if "classify" in step_name.lower():
            return {
                "step": step_name,
                "status": "completed",
                "output": {"classification": "document_type_a", "confidence": 0.95}
            }
        elif "extract" in step_name.lower():
            return {
                "step": step_name,
                "status": "completed",
                "output": {"extracted_data": {"key1": "value1", "key2": "value2"}}
            }
        elif "process" in step_name.lower():
            return {
                "step": step_name,
                "status": "completed",
                "output": {"processed": True, "records": 10}
            }
        else:
            return {
                "step": step_name,
                "status": "completed",
                "output": f"Executed: {action}"
            }
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Execute workflow steps.
        
        Args:
            task: Not used directly
            context: Must contain 'steps' array from PlannerAgent
            
        Returns:
            AgentResponse with execution results
        """
        context = context or {}
        steps = context.get("steps", [])
        
        if not steps:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="No steps provided for execution"
            )
        
        execution_results = []
        failed_steps = []
        
        for step in steps:
            step_name = step.get("name", "unknown")
            
            try:
                if self.mock_mode:
                    result = self._mock_execute_step(step)
                else:
                    # Real execution via workflow engine
                    result = self.workflow_engine.execute_step(step_name)
                    if "error" in result:
                        failed_steps.append(step_name)
                
                execution_results.append(result)
                
            except Exception as e:
                failed_steps.append(step_name)
                execution_results.append({
                    "step": step_name,
                    "status": "failed",
                    "error": str(e)
                })
        
        # Determine overall status
        if failed_steps:
            status = AgentStatus.FAILURE
            error = f"Failed steps: {', '.join(failed_steps)}"
        else:
            status = AgentStatus.SUCCESS
            error = None
        
        return AgentResponse(
            status=status,
            content=json.dumps(execution_results, indent=2),
            metadata={
                "steps_executed": len(steps),
                "steps_succeeded": len(steps) - len(failed_steps),
                "steps_failed": len(failed_steps),
                "failed_steps": failed_steps,
                "mock_mode": self.mock_mode,
                "results": execution_results
            },
            error=error
        )


class EvaluationAgent(BaseAgent):
    """
    Agent for workflow output evaluation.
    
    Validates that workflow execution produced complete and correct outputs.
    Checks against success criteria defined in configuration.
    """
    
    def __init__(self, llm_client: OpenAI, config: Dict[str, Any] = None):
        super().__init__(name="EvaluationAgent", config=config)
        self.client = llm_client
        self.model = config.get("model", "gpt-4-turbo-preview")
        self.success_criteria = config.get("success_criteria", [
            "all_steps_completed",
            "no_errors",
            "output_generated"
        ])
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Evaluate workflow execution results.
        
        Args:
            task: Original user request
            context: Must contain 'execution_results' and 'steps'
            
        Returns:
            AgentResponse with evaluation result
        """
        context = context or {}
        execution_results = context.get("execution_results", [])
        original_steps = context.get("steps", [])
        original_request = context.get("original_request", task)
        
        if not execution_results:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="No execution results provided for evaluation"
            )
        
        # Check basic success criteria
        all_completed = all(
            result.get("status") == "completed" 
            for result in execution_results
        )
        no_errors = not any("error" in result for result in execution_results)
        has_outputs = all("output" in result for result in execution_results)
        
        # LLM-based evaluation for completeness
        results_summary = json.dumps(execution_results, indent=2)
        
        prompt = f"""Evaluate whether the workflow execution successfully completed the user's request.

Original Request: {original_request}

Execution Results:
{results_summary}

Success Criteria:
- All steps completed successfully
- No errors occurred
- Outputs were generated for all steps
- Outputs address the original request

Return a JSON object with:
- "passed": boolean indicating overall success
- "completeness": float 0.0-1.0 (how complete is the output)
- "quality": float 0.0-1.0 (quality of outputs)
- "missing_outputs": array of missing outputs
- "issues": array of any issues found
- "reasoning": explanation of evaluation

JSON:"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a workflow evaluation system. Evaluate execution completeness and quality. Return only valid JSON."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            
            eval_json = response.choices[0].message.content
            
            try:
                parsed = json.loads(eval_json)
                passed = parsed.get("passed", False)
                
                # Combine LLM evaluation with rule-based checks
                rule_based_passed = all_completed and no_errors and has_outputs
                final_passed = passed and rule_based_passed
                
                return AgentResponse(
                    status=AgentStatus.SUCCESS if final_passed else AgentStatus.FAILURE,
                    content=eval_json,
                    metadata={
                        "model": self.model,
                        "evaluation": parsed,
                        "rule_based_checks": {
                            "all_completed": all_completed,
                            "no_errors": no_errors,
                            "has_outputs": has_outputs
                        },
                        "final_passed": final_passed
                    }
                )
            except json.JSONDecodeError:
                # Fallback to rule-based evaluation
                passed = all_completed and no_errors and has_outputs
                return AgentResponse(
                    status=AgentStatus.SUCCESS if passed else AgentStatus.FAILURE,
                    content=json.dumps({
                        "passed": passed,
                        "reasoning": "Rule-based evaluation (LLM evaluation failed to parse)",
                        "all_completed": all_completed,
                        "no_errors": no_errors,
                        "has_outputs": has_outputs
                    }),
                    metadata={
                        "rule_based_only": True
                    }
                )
        except Exception as e:
            # Fallback to rule-based evaluation
            passed = all_completed and no_errors and has_outputs
            return AgentResponse(
                status=AgentStatus.SUCCESS if passed else AgentStatus.FAILURE,
                content=json.dumps({
                    "passed": passed,
                    "reasoning": f"Rule-based evaluation (LLM evaluation error: {str(e)})",
                    "all_completed": all_completed,
                    "no_errors": no_errors,
                    "has_outputs": has_outputs
                }),
                metadata={
                    "rule_based_only": True,
                    "error": str(e)
                }
            )

