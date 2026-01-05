"""
Workflow orchestrator that coordinates all agents and state transitions.

This orchestrator manages the complete workflow lifecycle:
1. Intent classification
2. Planning
3. Execution
4. Evaluation
5. Final response
"""

import sys
from pathlib import Path
from typing import Dict, Any, Optional

# Add shared modules to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.agents.base_agent import AgentResponse, AgentStatus
from src.workflow_engine import WorkflowEngine, WorkflowState
from src.agents import IntentAgent, PlannerAgent, ExecutionAgent, EvaluationAgent
import json


class WorkflowOrchestrator:
    """
    Orchestrates the complete workflow automation pipeline.
    
    Manages state transitions and coordinates all agents to execute
    user requests through structured workflows.
    """
    
    def __init__(
        self,
        intent_agent: IntentAgent,
        planner_agent: PlannerAgent,
        execution_agent: ExecutionAgent,
        evaluation_agent: EvaluationAgent,
        workflow_engine: WorkflowEngine,
        config: Dict[str, Any] = None
    ):
        """
        Initialize orchestrator.
        
        Args:
            intent_agent: Intent classification agent
            planner_agent: Workflow planning agent
            execution_agent: Step execution agent
            evaluation_agent: Output evaluation agent
            workflow_engine: Workflow state machine engine
            config: Configuration dictionary
        """
        self.intent_agent = intent_agent
        self.planner_agent = planner_agent
        self.execution_agent = execution_agent
        self.evaluation_agent = evaluation_agent
        self.workflow_engine = workflow_engine
        self.config = config or {}
    
    def execute(self, user_request: str) -> Dict[str, Any]:
        """
        Execute complete workflow pipeline.
        
        Args:
            user_request: User's request text
            
        Returns:
            Dictionary with execution results and metadata
        """
        execution_metadata = {
            "request": user_request,
            "pipeline_steps": []
        }
        
        # Step 1: Intent Classification
        self.workflow_engine.transition(WorkflowState.CLASSIFYING)
        intent_response = self.intent_agent.execute(user_request)
        
        execution_metadata["pipeline_steps"].append({
            "step": "intent_classification",
            "status": intent_response.status.value
        })
        
        if intent_response.status != AgentStatus.SUCCESS:
            self.workflow_engine.transition(WorkflowState.FAILED)
            return {
                "success": False,
                "error": f"Intent classification failed: {intent_response.error}",
                "metadata": execution_metadata
            }
        
        # Parse intent
        try:
            intent_data = json.loads(intent_response.content)
            intent = intent_data.get("intent", "other")
            confidence = intent_data.get("confidence", 0.0)
        except json.JSONDecodeError:
            self.workflow_engine.transition(WorkflowState.FAILED)
            return {
                "success": False,
                "error": "Failed to parse intent classification",
                "metadata": execution_metadata
            }
        
        execution_metadata["intent"] = intent
        execution_metadata["intent_confidence"] = confidence
        
        # Step 2: Planning
        self.workflow_engine.transition(WorkflowState.PLANNING)
        planner_response = self.planner_agent.execute(
            user_request,
            context={"intent": intent}
        )
        
        execution_metadata["pipeline_steps"].append({
            "step": "planning",
            "status": planner_response.status.value
        })
        
        if planner_response.status != AgentStatus.SUCCESS:
            self.workflow_engine.transition(WorkflowState.FAILED)
            return {
                "success": False,
                "error": f"Planning failed: {planner_response.error}",
                "metadata": execution_metadata
            }
        
        # Parse plan
        try:
            plan_data = json.loads(planner_response.content)
            steps = plan_data.get("steps", [])
        except json.JSONDecodeError:
            self.workflow_engine.transition(WorkflowState.FAILED)
            return {
                "success": False,
                "error": "Failed to parse workflow plan",
                "metadata": execution_metadata
            }
        
        execution_metadata["plan"] = plan_data
        execution_metadata["step_count"] = len(steps)
        
        # Step 3: Execution
        self.workflow_engine.transition(WorkflowState.EXECUTING)
        execution_response = self.execution_agent.execute(
            "",
            context={"steps": steps}
        )
        
        execution_metadata["pipeline_steps"].append({
            "step": "execution",
            "status": execution_response.status.value,
            "steps_executed": execution_response.metadata.get("steps_executed", 0),
            "steps_succeeded": execution_response.metadata.get("steps_succeeded", 0)
        })
        
        if execution_response.status != AgentStatus.SUCCESS:
            self.workflow_engine.transition(WorkflowState.FAILED)
            return {
                "success": False,
                "error": f"Execution failed: {execution_response.error}",
                "metadata": execution_metadata,
                "execution_results": execution_response.metadata.get("results", [])
            }
        
        # Parse execution results
        try:
            execution_results = json.loads(execution_response.content)
        except json.JSONDecodeError:
            execution_results = execution_response.metadata.get("results", [])
        
        execution_metadata["execution_results"] = execution_results
        
        # Step 4: Evaluation
        self.workflow_engine.transition(WorkflowState.EVALUATING)
        eval_response = self.evaluation_agent.execute(
            user_request,
            context={
                "original_request": user_request,
                "steps": steps,
                "execution_results": execution_results
            }
        )
        
        execution_metadata["pipeline_steps"].append({
            "step": "evaluation",
            "status": eval_response.status.value
        })
        
        # Parse evaluation
        try:
            eval_data = json.loads(eval_response.content)
            evaluation_passed = eval_data.get("passed", False)
        except json.JSONDecodeError:
            evaluation_passed = eval_response.metadata.get("final_passed", False)
            eval_data = eval_response.metadata.get("evaluation", {})
        
        execution_metadata["evaluation"] = eval_data
        
        # Final state transition
        if evaluation_passed:
            self.workflow_engine.transition(WorkflowState.COMPLETED)
            return {
                "success": True,
                "intent": intent,
                "plan": plan_data,
                "execution_results": execution_results,
                "evaluation": eval_data,
                "metadata": execution_metadata
            }
        else:
            self.workflow_engine.transition(WorkflowState.FAILED)
            return {
                "success": False,
                "error": "Workflow evaluation failed",
                "intent": intent,
                "plan": plan_data,
                "execution_results": execution_results,
                "evaluation": eval_data,
                "metadata": execution_metadata
            }

