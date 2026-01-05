"""
Base agent class for all agents in the system.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum


class AgentStatus(Enum):
    """Agent execution status."""
    SUCCESS = "success"
    FAILURE = "failure"
    RETRY = "retry"


@dataclass
class AgentResponse:
    """Standard agent response format."""
    status: AgentStatus
    content: str
    metadata: Dict[str, Any]
    error: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "status": self.status.value,
            "content": self.content,
            "metadata": self.metadata,
            "error": self.error
        }


class BaseAgent(ABC):
    """Base class for all agents."""
    
    def __init__(self, name: str, config: Dict[str, Any] = None):
        """
        Initialize agent.
        
        Args:
            name: Agent name
            config: Configuration dictionary
        """
        self.name = name
        self.config = config or {}
    
    @abstractmethod
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Execute agent task.
        
        Args:
            task: Task description or input
            context: Additional context for the task
            
        Returns:
            AgentResponse with results
        """
        pass
    
    def validate_input(self, task: str) -> bool:
        """Validate input before execution."""
        return bool(task and isinstance(task, str))
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"

