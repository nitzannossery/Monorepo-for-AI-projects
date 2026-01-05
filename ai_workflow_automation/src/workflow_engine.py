"""
Workflow engine with state machine.
"""

from enum import Enum
from typing import Dict, Any, List, Optional
from dataclasses import dataclass


class WorkflowState(Enum):
    """Workflow execution states."""
    PENDING = "pending"
    CLASSIFYING = "classifying"
    PLANNING = "planning"
    EXECUTING = "executing"
    EVALUATING = "evaluating"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class WorkflowStep:
    """Represents a workflow step."""
    name: str
    action: str
    status: str = "pending"
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class WorkflowEngine:
    """Workflow execution engine with state machine."""
    
    def __init__(self, config: Dict[str, Any] = None):
        """
        Initialize workflow engine.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config or {}
        self.state = WorkflowState.PENDING
        self.steps: List[WorkflowStep] = []
        self.context: Dict[str, Any] = {}
    
    def transition(self, new_state: WorkflowState):
        """Transition to new state."""
        # Validate transition
        valid_transitions = {
            WorkflowState.PENDING: [WorkflowState.CLASSIFYING],
            WorkflowState.CLASSIFYING: [WorkflowState.PLANNING],
            WorkflowState.PLANNING: [WorkflowState.EXECUTING],
            WorkflowState.EXECUTING: [WorkflowState.EVALUATING],
            WorkflowState.EVALUATING: [WorkflowState.COMPLETED, WorkflowState.FAILED],
        }
        
        if new_state in valid_transitions.get(self.state, []):
            self.state = new_state
            return True
        return False
    
    def add_step(self, step: WorkflowStep):
        """Add a workflow step."""
        self.steps.append(step)
    
    def execute_step(self, step_name: str) -> Dict[str, Any]:
        """Execute a workflow step (mocked)."""
        # Mock execution - replace with real implementation
        step = next((s for s in self.steps if s.name == step_name), None)
        if step:
            step.status = "completed"
            step.result = {"output": f"Executed {step_name}"}
            return step.result
        return {"error": f"Step {step_name} not found"}
    
    def get_status(self) -> Dict[str, Any]:
        """Get current workflow status."""
        return {
            "state": self.state.value,
            "steps": [{"name": s.name, "status": s.status} for s in self.steps],
            "context": self.context
        }

