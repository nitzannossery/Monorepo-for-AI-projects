"""
Production-grade specialized agents for legal document processing.

This module implements the core agents for the Agentic Legal Secretary system.
All agents enforce strict no-hallucination policies and work exclusively with
retrieved context to ensure accuracy and reliability.
"""

import sys
import json
from pathlib import Path
from typing import Dict, Any, List, Optional

# Add shared modules to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from shared.agents.base_agent import BaseAgent, AgentResponse, AgentStatus
from shared.retrieval.retriever import Retriever
from shared.evaluation.evaluator import Evaluator, EvaluationResult
from openai import OpenAI


class RetrievalAgent(BaseAgent):
    """
    Agent for hierarchical RAG retrieval with metadata filtering.
    
    This agent retrieves relevant document chunks from the vector database
    based on the query. It supports metadata filtering for document type,
    date ranges, and other structured attributes.
    """
    
    def __init__(self, retriever: Retriever, config: Dict[str, Any] = None):
        """
        Initialize retrieval agent.
        
        Args:
            retriever: Retriever instance for vector search
            config: Configuration dictionary with top_k, similarity_threshold, etc.
        """
        super().__init__(name="RetrievalAgent", config=config)
        self.retriever = retriever
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Retrieve relevant document chunks for a query.
        
        Args:
            task: The search query
            context: Optional context with metadata filters
            
        Returns:
            AgentResponse containing retrieved chunks with metadata
        """
        context = context or {}
        top_k = self.config.get("top_k", 5)
        filter_metadata = context.get("metadata_filter", None)
        
        if not self.validate_input(task):
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="Invalid query input"
            )
        
        try:
            results = self.retriever.retrieve(
                query=task,
                top_k=top_k,
                filter_metadata=filter_metadata
            )
            
            if not results:
                return AgentResponse(
                    status=AgentStatus.FAILURE,
                    content="",
                    metadata={"query": task},
                    error="No relevant documents found"
                )
            
            # Format results for downstream agents
            retrieved_context = "\n\n".join([
                f"[Chunk {i+1}]\n{result['text']}" 
                for i, result in enumerate(results)
            ])
            
            return AgentResponse(
                status=AgentStatus.SUCCESS,
                content=retrieved_context,
                metadata={
                    "results_count": len(results),
                    "query": task,
                    "chunks": results,
                    "total_chars": len(retrieved_context)
                }
            )
        except Exception as e:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={"query": task},
                error=f"Retrieval error: {str(e)}"
            )


class SummarizationAgent(BaseAgent):
    """
    Agent for legal document summarization with strict context enforcement.
    
    This agent summarizes legal documents using ONLY the retrieved context.
    It explicitly instructs the LLM to not add any information not present
    in the provided context, enforcing a no-hallucination policy.
    """
    
    def __init__(self, llm_client: OpenAI, config: Dict[str, Any] = None):
        """
        Initialize summarization agent.
        
        Args:
            llm_client: OpenAI client instance
            config: Configuration with model, max_length, focus_areas
        """
        super().__init__(name="SummarizationAgent", config=config)
        self.client = llm_client
        self.model = config.get("model", "gpt-4-turbo-preview")
        self.max_length = config.get("max_length", 1000)
        self.focus_areas = config.get("focus_areas", ["facts", "legal_issues", "timeline"])
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Summarize legal documents strictly from retrieved context.
        
        Args:
            task: The question or summarization request
            context: Must contain 'retrieved_context' key with document chunks
            
        Returns:
            AgentResponse with summary that only uses provided context
        """
        context = context or {}
        retrieved_context = context.get("retrieved_context", "")
        
        if not retrieved_context:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="No retrieved context provided. Cannot summarize without context."
            )
        
        focus_areas_str = ", ".join(self.focus_areas)
        
        prompt = f"""You are a legal document summarization system. Your task is to summarize the provided legal document chunks.

CRITICAL RULES:
1. Use ONLY information present in the provided context below
2. Do NOT add any information not explicitly stated in the context
3. If information is missing, state that it is not available in the provided context
4. Focus on: {focus_areas_str}

Context from retrieved documents:
{retrieved_context}

Question/Task: {task}

Provide a concise summary (maximum {self.max_length} characters) that:
- Uses only facts from the provided context
- Clearly indicates when information is not available
- Focuses on {focus_areas_str}

Summary:"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a legal document summarization assistant. You must only use information explicitly stated in the provided context. Never add information not present in the context."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                max_tokens=self.max_length // 2  # Approximate token count
            )
            
            summary = response.choices[0].message.content.strip()
            
            return AgentResponse(
                status=AgentStatus.SUCCESS,
                content=summary,
                metadata={
                    "model": self.model,
                    "length": len(summary),
                    "focus_areas": self.focus_areas
                }
            )
        except Exception as e:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error=f"Summarization error: {str(e)}"
            )


class PrecisionAgent(BaseAgent):
    """
    Agent for precise extraction of timelines, dates, entities, and key facts.
    
    This agent extracts structured information from legal documents with high
    precision. It returns JSON-formatted data for programmatic use.
    """
    
    def __init__(self, llm_client: OpenAI, config: Dict[str, Any] = None):
        """
        Initialize precision agent.
        
        Args:
            llm_client: OpenAI client instance
            config: Configuration with model, extract_timeline, extract_facts, fact_types
        """
        super().__init__(name="PrecisionAgent", config=config)
        self.client = llm_client
        self.model = config.get("model", "gpt-4-turbo-preview")
        self.extract_timeline = config.get("extract_timeline", True)
        self.extract_facts = config.get("extract_facts", True)
        self.fact_types = config.get("fact_types", ["dates", "parties", "claims", "decisions"])
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Extract timeline and key facts from legal documents.
        
        Args:
            task: Extraction request or question
            context: Must contain 'retrieved_context' with document chunks
            
        Returns:
            AgentResponse with JSON-formatted extracted data
        """
        context = context or {}
        retrieved_context = context.get("retrieved_context", "")
        
        if not retrieved_context:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="No retrieved context provided. Cannot extract without context."
            )
        
        extraction_tasks = []
        if self.extract_timeline:
            extraction_tasks.append("timeline of events in chronological order")
        if self.extract_facts:
            fact_types_str = ", ".join(self.fact_types)
            extraction_tasks.append(f"key facts: {fact_types_str}")
        
        tasks_str = "\n".join([f"- {task}" for task in extraction_tasks])
        
        prompt = f"""Extract structured information from the following legal document chunks.

CRITICAL RULES:
1. Extract ONLY information explicitly stated in the provided context
2. Do NOT infer or add information not present in the context
3. If information is missing, use null or empty arrays
4. Return valid JSON only

Context from retrieved documents:
{retrieved_context}

Extract the following:
{tasks_str}

Return a JSON object with this structure:
{{
    "timeline": [
        {{"date": "YYYY-MM-DD or description", "event": "event description", "source": "chunk reference"}}
    ],
    "facts": {{
        "dates": ["list of important dates"],
        "parties": ["list of parties/entities"],
        "claims": ["list of legal claims"],
        "decisions": ["list of decisions/rulings"]
    }},
    "entities": ["list of key entities mentioned"],
    "missing_information": ["list of information requested but not found in context"]
}}

JSON:"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a precision extraction system. Extract only information explicitly stated in the provided context. Return valid JSON only."
                    },
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            
            extracted_json = response.choices[0].message.content
            
            # Validate JSON
            try:
                parsed = json.loads(extracted_json)
            except json.JSONDecodeError:
                return AgentResponse(
                    status=AgentStatus.FAILURE,
                    content="",
                    metadata={},
                    error="Failed to parse extracted JSON"
                )
            
            return AgentResponse(
                status=AgentStatus.SUCCESS,
                content=extracted_json,
                metadata={
                    "model": self.model,
                    "format": "json",
                    "extracted_timeline": self.extract_timeline,
                    "extracted_facts": self.extract_facts
                }
            )
        except Exception as e:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error=f"Extraction error: {str(e)}"
            )


class EvaluationAgent(BaseAgent):
    """
    Agent for LLM-as-a-Judge evaluation with strict thresholds.
    
    This agent evaluates answers against retrieved context using the shared
    evaluation framework. It enforces hard thresholds and detects hallucinations.
    """
    
    def __init__(self, evaluator: Evaluator, config: Dict[str, Any] = None):
        """
        Initialize evaluation agent.
        
        Args:
            evaluator: Evaluator instance from shared.evaluation
            config: Configuration with strict_mode, auto_reject, thresholds
        """
        super().__init__(name="EvaluationAgent", config=config)
        self.evaluator = evaluator
        self.strict_mode = config.get("strict_mode", True)
        self.auto_reject = config.get("auto_reject", True)
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Evaluate an answer against retrieved context.
        
        Args:
            task: Not used directly, evaluation uses context
            context: Must contain 'question', 'retrieved_context', and 'answer'
            
        Returns:
            AgentResponse with evaluation result and pass/fail status
        """
        context = context or {}
        
        question = context.get("question", "")
        retrieved_context = context.get("retrieved_context", "")
        answer = context.get("answer", "")
        
        if not all([question, retrieved_context, answer]):
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="Missing required context: question, retrieved_context, or answer"
            )
        
        try:
            from shared.evaluation.prompts import EVALUATION_PROMPT
            
            result = self.evaluator.evaluate(
                question=question,
                context=retrieved_context,
                answer=answer,
                evaluation_prompt=EVALUATION_PROMPT,
                strict_mode=self.strict_mode
            )
            
            # Determine status based on evaluation result
            if result.status.value == "pass":
                status = AgentStatus.SUCCESS
            else:
                status = AgentStatus.FAILURE if self.auto_reject else AgentStatus.RETRY
            
            return AgentResponse(
                status=status,
                content=json.dumps(result.to_dict(), indent=2),
                metadata={
                    "evaluation_result": result.to_dict(),
                    "passes_threshold": result.status.value == "pass",
                    "hallucination_detected": result.hallucination_detected
                }
            )
        except Exception as e:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error=f"Evaluation error: {str(e)}"
            )


class LegalSecretaryManagerAgent(BaseAgent):
    """
    Manager agent that orchestrates the full legal secretary pipeline.
    
    This agent coordinates the flow:
    1. Retrieval → Get relevant context
    2. Specialized Agent → Generate answer (Summarization or Precision)
    3. Evaluation → Validate answer quality
    4. Retry if needed → One retry attempt with same context
    5. Final response → Return result or explicit failure
    
    Enforces strict no-hallucination policy and hard evaluation thresholds.
    """
    
    def __init__(
        self,
        retrieval_agent: RetrievalAgent,
        summarization_agent: SummarizationAgent,
        precision_agent: PrecisionAgent,
        evaluation_agent: EvaluationAgent,
        config: Dict[str, Any] = None
    ):
        """
        Initialize manager agent.
        
        Args:
            retrieval_agent: Retrieval agent instance
            summarization_agent: Summarization agent instance
            precision_agent: Precision extraction agent instance
            evaluation_agent: Evaluation agent instance
            config: Configuration dictionary
        """
        super().__init__(name="LegalSecretaryManagerAgent", config=config)
        self.retrieval_agent = retrieval_agent
        self.summarization_agent = summarization_agent
        self.precision_agent = precision_agent
        self.evaluation_agent = evaluation_agent
        self.max_retries = config.get("max_retries", 1)
    
    def _determine_agent_type(self, query: str) -> str:
        """
        Determine which specialized agent to use based on query.
        
        Args:
            query: User query
            
        Returns:
            Agent type: "summarization" or "precision"
        """
        query_lower = query.lower()
        
        # Precision extraction keywords
        precision_keywords = [
            "extract", "timeline", "dates", "facts", "entities",
            "parties", "claims", "decisions", "when", "who", "what happened"
        ]
        
        # Summarization keywords
        summarization_keywords = [
            "summarize", "summary", "overview", "explain", "describe",
            "what is", "tell me about"
        ]
        
        if any(keyword in query_lower for keyword in precision_keywords):
            return "precision"
        elif any(keyword in query_lower for keyword in summarization_keywords):
            return "summarization"
        else:
            # Default to summarization for general queries
            return "summarization"
    
    def _execute_with_retry(
        self,
        question: str,
        retrieved_context: str,
        agent_type: str,
        attempt: int = 0
    ) -> tuple[AgentResponse, Optional[EvaluationResult]]:
        """
        Execute specialized agent and evaluate, with retry logic.
        
        Args:
            question: User question
            retrieved_context: Retrieved document context
            agent_type: "summarization" or "precision"
            attempt: Current attempt number
            
        Returns:
            Tuple of (agent_response, evaluation_result)
        """
        # Select agent
        if agent_type == "precision":
            specialized_agent = self.precision_agent
        else:
            specialized_agent = self.summarization_agent
        
        # Execute specialized agent
        agent_response = specialized_agent.execute(
            task=question,
            context={"retrieved_context": retrieved_context}
        )
        
        if agent_response.status != AgentStatus.SUCCESS:
            return agent_response, None
        
        # Evaluate answer
        eval_response = self.evaluation_agent.execute(
            task="",
            context={
                "question": question,
                "retrieved_context": retrieved_context,
                "answer": agent_response.content
            }
        )
        
        # Parse evaluation result
        eval_result = None
        if eval_response.metadata.get("evaluation_result"):
            eval_result_dict = eval_response.metadata["evaluation_result"]
            from shared.evaluation.evaluator import EvaluationStatus
            eval_result = EvaluationResult(
                status=EvaluationStatus.PASS if eval_result_dict["status"] == "pass" else EvaluationStatus.FAIL,
                scores=eval_result_dict["scores"],
                hallucination_detected=eval_result_dict["hallucination_detected"],
                missing_coverage=eval_result_dict["missing_coverage"],
                improvement_actions=eval_result_dict["improvement_actions"],
                reasoning=eval_result_dict["reasoning"]
            )
        
        # Check if retry needed
        if eval_result and eval_result.status.value == "fail" and attempt < self.max_retries:
            # Retry with same context (no new retrieval)
            return self._execute_with_retry(
                question=question,
                retrieved_context=retrieved_context,
                agent_type=agent_type,
                attempt=attempt + 1
            )
        
        return agent_response, eval_result
    
    def execute(self, task: str, context: Dict[str, Any] = None) -> AgentResponse:
        """
        Execute full pipeline: retrieval → specialized agent → evaluation → retry if needed.
        
        Args:
            task: User question or query
            context: Optional context (not typically used)
            
        Returns:
            AgentResponse with final answer or explicit failure
        """
        if not self.validate_input(task):
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata={},
                error="Invalid query input"
            )
        
        question = task
        execution_metadata = {
            "question": question,
            "pipeline_steps": []
        }
        
        # Step 1: Retrieval
        retrieval_response = self.retrieval_agent.execute(
            task=question,
            context=context
        )
        
        execution_metadata["pipeline_steps"].append({
            "step": "retrieval",
            "status": retrieval_response.status.value,
            "chunks_retrieved": retrieval_response.metadata.get("results_count", 0)
        })
        
        if retrieval_response.status != AgentStatus.SUCCESS:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata=execution_metadata,
                error=f"Retrieval failed: {retrieval_response.error}"
            )
        
        retrieved_context = retrieval_response.content
        
        # Step 2: Determine agent type
        agent_type = self._determine_agent_type(question)
        execution_metadata["selected_agent"] = agent_type
        
        # Step 3: Execute specialized agent with evaluation and retry
        agent_response, eval_result = self._execute_with_retry(
            question=question,
            retrieved_context=retrieved_context,
            agent_type=agent_type
        )
        
        execution_metadata["pipeline_steps"].append({
            "step": agent_type,
            "status": agent_response.status.value,
            "attempts": 1 + (1 if eval_result and eval_result.status.value == "fail" and self.max_retries > 0 else 0)
        })
        
        if agent_response.status != AgentStatus.SUCCESS:
            return AgentResponse(
                status=AgentStatus.FAILURE,
                content="",
                metadata=execution_metadata,
                error=f"{agent_type} agent failed: {agent_response.error}"
            )
        
        # Step 4: Evaluation
        if eval_result:
            execution_metadata["evaluation"] = eval_result.to_dict()
            execution_metadata["pipeline_steps"].append({
                "step": "evaluation",
                "status": eval_result.status.value,
                "hallucination_detected": eval_result.hallucination_detected,
                "scores": eval_result.scores
            })
            
            # Final check: if evaluation failed after retries, return explicit failure
            if eval_result.status.value == "fail":
                return AgentResponse(
                    status=AgentStatus.FAILURE,
                    content=agent_response.content,  # Include answer for debugging
                    metadata=execution_metadata,
                    error=f"Answer failed evaluation: {eval_result.reasoning}. Scores: {eval_result.scores}"
                )
        
        # Success: return answer with full metadata
        return AgentResponse(
            status=AgentStatus.SUCCESS,
            content=agent_response.content,
            metadata=execution_metadata
        )

