"""
Manager agent for task routing and orchestration.
"""

from typing import Dict, Any, List, Optional
from .base_agent import BaseAgent, AgentResponse, AgentStatus


class ManagerAgent(BaseAgent):
    """Manages task routing and agent orchestration."""
    
    def __init__(self, agents: Dict[str, BaseAgent] = None, config: Dict[str, Any] = None):
        """
        Initialize manager agent.
        
        Args:
            agents: Dictionary of available agents by name
            config: Configuration dictionary
        """
        super().__init__(name="ManagerAgent", config=config)
        self.agents = agents or {}
    
    def register_agent(self, name: str, agent: BaseAgent):
        """Register an agent."""
        self.agents[name] = agent
    
    def route_task(self, task: str, context: Dict[str, Any] = None) -> str:
        """
        Route task to appropriate agent.
        
        Args:
            task: Task description
            context: Additional context
            
        Returns:
            Name of agent to handle the task
        """
        # Simple routing logic - can be enhanced with LLM-based routing
        task_lower = task.lower()
        
        if any(keyword in task_lower for keyword in ["retrieve", "search", "find", "get"]):
            return "retrieval"
        elif any(keyword in task_lower for keyword in ["summarize", "summary"]):
            return "summarization"
        elif any(keyword in task_lower for keyword in ["extract", "timeline", "facts"]):
            return "precision"
        elif any(keyword in task_lower for keyword in ["evaluate", "assess", "judge"]):
            return "evaluation"
        else:
            return "default"
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Execute task by routing to appropriate agent.
        
        Args:
            task: Task description
            context: Additional context
            
        Returns:
            AgentResponse from the executing agent
        """
        if not self.validate_input(task):
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="Invalid task input"
            )
        
        # Route to appropriate agent
        agent_name = self.route_task(task, context)
        
        if agent_name not in self.agents:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={"routed_to": agent_name},
                error=f"Agent '{agent_name}' not found"
            )
        
        # Execute agent
        agent = self.agents[agent_name]
        return agent.execute(task, context)

