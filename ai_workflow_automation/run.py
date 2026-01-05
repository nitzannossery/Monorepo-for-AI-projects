#!/usr/bin/env python3
"""
Main entry point for AI Workflow Automation.

Demonstrates complete workflow orchestration:
1. Intent classification
2. Workflow planning
3. Step execution
4. Output evaluation
5. Final response
"""

import sys
import os
import argparse
import json
from pathlib import Path

# Add parent directory to path for shared modules
sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent))

from shared.utils.logging import setup_logging
from shared.utils.config import load_config
from openai import OpenAI

from src.workflow_engine import WorkflowEngine
from src.agents import IntentAgent, PlannerAgent, ExecutionAgent, EvaluationAgent
from src.orchestrator import WorkflowOrchestrator

# Setup logging
logger = setup_logging(level="INFO")

# Load config
config = load_config("config.yaml")


def initialize_components(config: dict) -> WorkflowOrchestrator:
    """
    Initialize all components and return orchestrator.
    
    Args:
        config: Configuration dictionary
        
    Returns:
        WorkflowOrchestrator instance
    """
    logger.info("Initializing workflow automation components...")
    
    # Initialize OpenAI client
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable not set")
    
    llm_client = OpenAI(api_key=api_key)
    model = config.get("llm", {}).get("model", "gpt-4-turbo-preview")
    
    # Initialize workflow engine
    workflow_engine = WorkflowEngine(config=config.get("state_machine", {}))
    
    # Initialize agents
    intent_config = config.get("intent", {})
    intent_agent = IntentAgent(
        llm_client=llm_client,
        config={**intent_config, "model": model}
    )
    
    planner_config = config.get("planner", {})
    planner_agent = PlannerAgent(
        llm_client=llm_client,
        config={**planner_config, "model": model}
    )
    
    execution_config = config.get("execution", {})
    execution_agent = ExecutionAgent(
        workflow_engine=workflow_engine,
        config=execution_config
    )
    
    eval_config = config.get("evaluation", {})
    evaluation_agent = EvaluationAgent(
        llm_client=llm_client,
        config={**eval_config, "model": model}
    )
    
    # Initialize orchestrator
    orchestrator = WorkflowOrchestrator(
        intent_agent=intent_agent,
        planner_agent=planner_agent,
        execution_agent=execution_agent,
        evaluation_agent=evaluation_agent,
        workflow_engine=workflow_engine,
        config=config
    )
    
    logger.info("All components initialized successfully")
    return orchestrator


def process_request(orchestrator: WorkflowOrchestrator, request: str):
    """
    Process a user request through the complete workflow pipeline.
    
    Args:
        orchestrator: WorkflowOrchestrator instance
        request: User request text
    """
    print("\n" + "="*80)
    print(f"Processing Request: {request}")
    print("="*80 + "\n")
    
    result = orchestrator.execute(request)
    
    # Display results
    if result["success"]:
        print("✅ WORKFLOW COMPLETED SUCCESSFULLY\n")
        
        print(f"Intent: {result['intent']}")
        print(f"\nPlan ({result['metadata']['step_count']} steps):")
        for i, step in enumerate(result["plan"]["steps"], 1):
            print(f"  {i}. {step['name']}: {step['action']}")
        
        print(f"\nExecution Results:")
        for i, exec_result in enumerate(result["execution_results"], 1):
            step_name = exec_result.get("step", "unknown")
            status = exec_result.get("status", "unknown")
            output = exec_result.get("output", {})
            print(f"  {i}. {step_name}: {status}")
            if isinstance(output, dict) and output:
                print(f"     Output: {json.dumps(output, indent=6)}")
        
        print(f"\nEvaluation:")
        eval_data = result.get("evaluation", {})
        if isinstance(eval_data, dict):
            print(f"  Passed: {eval_data.get('passed', 'N/A')}")
            print(f"  Completeness: {eval_data.get('completeness', 'N/A')}")
            print(f"  Quality: {eval_data.get('quality', 'N/A')}")
            if eval_data.get("reasoning"):
                print(f"  Reasoning: {eval_data['reasoning']}")
    else:
        print("❌ WORKFLOW FAILED\n")
        print(f"Error: {result.get('error', 'Unknown error')}")
        
        if result.get("metadata", {}).get("pipeline_steps"):
            print("\nPipeline Steps:")
            for step in result["metadata"]["pipeline_steps"]:
                print(f"  - {step['step']}: {step['status']}")


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(description="AI Workflow Automation")
    parser.add_argument(
        "--request",
        type=str,
        help="User request to process"
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run demo scenarios"
    )
    
    args = parser.parse_args()
    
    logger.info("Starting AI Workflow Automation...")
    
    try:
        # Initialize components
        orchestrator = initialize_components(config)
        
        if args.request:
            # Process single request
            process_request(orchestrator, args.request)
        elif args.demo:
            # Run demo scenarios
            demo_scenarios = [
                "Process this legal document and extract key dates",
                "Analyze the financial report and generate a summary",
                "Classify incoming documents and route them appropriately"
            ]
            
            for scenario in demo_scenarios:
                process_request(orchestrator, scenario)
                print("\n" + "-"*80 + "\n")
        else:
            print("AI Workflow Automation - Ready")
            print("\nUsage:")
            print("  python run.py --request 'Your request here'")
            print("  python run.py --demo  # Run demo scenarios")
            print("\nMake sure OPENAI_API_KEY is set in your environment.")
    
    except Exception as e:
        logger.error(f"Error: {str(e)}")
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

