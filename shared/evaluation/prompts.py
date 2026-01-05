"""
Evaluation prompt templates.
"""

EVALUATION_PROMPT = """You are evaluating an AI system's answer to a question based on provided context.

Question: {question}

Context provided to the model:
{context}

Model's answer:
{answer}

Evaluate the answer and return a JSON object with the following structure:
{{
    "correctness": <float 0.0-1.0>,  // How factually correct is the answer?
    "relevance": <float 0.0-1.0>,    // How relevant is the answer to the question?
    "recall": <float 0.0-1.0>,       // How much of the relevant context was used?
    "evidence_quality": <float 0.0-1.0>,  // Quality of evidence cited
    "hallucination_detected": <boolean>,   // True if answer contains information not in context
    "missing_coverage": [<list of strings>],  // Important points from context not covered
    "improvement_actions": [<list of strings>],  // Specific actions to improve the answer
    "reasoning": "<string>"  // Brief explanation of scores
}}

Rules:
1. If the answer contains ANY information not present in the context, set hallucination_detected to true
2. Be strict - answers must be fully supported by context
3. Missing_coverage should list specific facts or points from context that were not addressed
4. Scores should reflect real-world production quality standards

Return ONLY the JSON object, no additional text."""

