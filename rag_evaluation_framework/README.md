# RAG Evaluation Framework

Enterprise-grade evaluation framework for RAG systems with LLM-as-a-Judge, strict thresholds, and zero-tolerance for hallucinations.

## Why Evaluation is the Hardest Part of RAG

Evaluation is often overlooked but is **the most critical component** of production RAG systems. Here's why:

### 1. **Hallucination Detection is Non-Trivial**

LLMs are fluent even when wrong. They can:
- Generate plausible-sounding answers with incorrect facts
- Add context that wasn't provided
- Make inferences that seem reasonable but aren't supported
- Confidently state information that doesn't exist in the source

**The Challenge**: Distinguishing between a good answer and a fluent hallucination requires deep understanding of both the question and the context.

### 2. **Context Coverage is Hard to Measure**

A good RAG answer should:
- Use all relevant information from the retrieved context
- Not miss important facts
- Balance completeness with conciseness

**The Challenge**: Measuring recall requires understanding what information is relevant and whether it was used.

### 3. **Evidence Quality is Subjective**

High-quality answers:
- Cite specific sections or facts from context
- Clearly tie claims to source material
- Provide traceable references

**The Challenge**: Different evaluators may have different standards for what constitutes "good evidence."

### 4. **Production Needs Binary Decisions**

In production, you need:
- Hard pass/fail decisions (not "mostly good")
- Actionable feedback for improvement
- Consistent evaluation across time

**The Challenge**: LLM-as-a-Judge can be inconsistent. Same answer might get different scores on different runs.

## LLM-as-a-Judge: Risks and Mitigations

### Risks

#### 1. **Inconsistency**
- **Risk**: Same answer evaluated multiple times may get different scores
- **Mitigation**: Use temperature=0.0, structured JSON output, explicit scoring rubrics

#### 2. **Bias Toward Fluency**
- **Risk**: Evaluator may favor fluent answers over accurate ones
- **Mitigation**: Explicit instructions to prioritize correctness, hallucination detection as primary check

#### 3. **Prompt Injection**
- **Risk**: Malicious content in answer could influence evaluator
- **Mitigation**: System prompts that explicitly ignore answer content for evaluation criteria

#### 4. **Threshold Gaming**
- **Risk**: Answers might be optimized to just pass thresholds
- **Mitigation**: Multiple metrics, strict thresholds, no partial success

#### 5. **Cost and Latency**
- **Risk**: LLM evaluation adds cost and latency
- **Mitigation**: Batch evaluation, caching, fallback to rule-based checks for obvious failures

### Our Mitigations

1. **Strict JSON Output**: No free-form text, only structured evaluation
2. **Hard Thresholds**: Enforced in code, not just prompts
3. **Hallucination First**: Any hallucination automatically fails
4. **Explicit Rubrics**: Detailed scoring criteria in prompt
5. **Temperature=0**: Deterministic evaluation
6. **Structured Reports**: EvaluationReport object with clear pass/fail

## Architecture

### Components

```
Evaluation Request
    ↓
Enhanced Evaluator (Wrapper)
    ↓
Base Evaluator (LLM-as-a-Judge)
    ↓
Structured JSON Response
    ↓
Threshold Checking (Code-based)
    ↓
EvaluationReport (Pass/Fail)
```

### EvaluationReport Object

The `EvaluationReport` provides:
- **Hard Pass/Fail**: Binary decision, no ambiguity
- **Failure Reasons**: Specific reasons for failure
- **Threshold Violations**: Which thresholds were violated and by how much
- **Full Evaluation**: Complete evaluation result with scores

### No Partial Success

This framework enforces **no partial success**. An answer either:
- ✅ **PASSES**: Meets all thresholds, no hallucinations
- ❌ **FAILS**: Violates any threshold or contains hallucinations

This is critical for production where you need clear decisions.

## Features

### 1. **Strict JSON Output**
- No free-form text in evaluation output
- Structured JSON only
- Validated before processing

### 2. **Hard Thresholds**
- Thresholds enforced in code, not just prompts
- Programmatic checking ensures consistency
- No subjective interpretation

### 3. **Hallucination Detection**
- Explicit hallucination detection in prompt
- Any hallucination causes automatic failure
- Correctness score capped at 0.5 if hallucination detected

### 4. **Actionable Feedback**
- `missing_coverage`: Specific facts not covered
- `improvement_actions`: Specific actions to improve
- Not vague suggestions

### 5. **Auditable Prompts**
- Evaluation prompts are version-controlled
- Changes are tracked and documented
- Deterministic evaluation

## Installation

```bash
cd rag_evaluation_framework
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from shared.evaluation.evaluator import Evaluator
from src.enhanced_evaluator import EnhancedEvaluator
from pathlib import Path

# Load evaluation prompt
with open("evaluation_prompt.txt", "r") as f:
    evaluation_prompt = f.read()

# Initialize evaluator
base_evaluator = Evaluator(
    model="gpt-4-turbo-preview",
    api_key=os.getenv("OPENAI_API_KEY"),
    thresholds={
        "correctness": 0.8,
        "relevance": 0.8,
        "recall": 0.7,
        "evidence_quality": 0.75
    }
)

enhanced_evaluator = EnhancedEvaluator(
    evaluator=base_evaluator,
    strict_mode=True
)

# Evaluate
report = enhanced_evaluator.evaluate(
    question="What happened on January 1st?",
    context="On January 1st, 2024, the company was founded.",
    answer="The company was founded on January 1st, 2024.",
    evaluation_prompt=evaluation_prompt
)

if report.passed:
    print("✅ Answer passed evaluation")
else:
    print("❌ Answer failed evaluation")
    print(f"Reasons: {report.failure_reasons}")
```

### Batch Evaluation

```python
evaluations = [
    {
        "question": "Question 1",
        "context": "Context 1",
        "answer": "Answer 1"
    },
    {
        "question": "Question 2",
        "context": "Context 2",
        "answer": "Answer 2"
    }
]

reports = enhanced_evaluator.evaluate_batch(
    evaluations=evaluations,
    evaluation_prompt=evaluation_prompt
)

for i, report in enumerate(reports):
    print(f"Evaluation {i+1}: {'✅ PASS' if report.passed else '❌ FAIL'}")
```

## Evaluation Output Example

```json
{
    "passed": false,
    "status": "FAIL",
    "evaluation": {
        "status": "fail",
        "scores": {
            "correctness": 0.6,
            "relevance": 0.9,
            "recall": 0.5,
            "evidence_quality": 0.7
        },
        "hallucination_detected": false,
        "missing_coverage": [
            "Contract term of 12 months",
            "Payment due monthly on the 15th"
        ],
        "improvement_actions": [
            "Include contract term information",
            "Mention payment schedule"
        ],
        "reasoning": "Answer is partially correct but missing key details..."
    },
    "failure_reasons": [
        "recall score 0.50 below threshold 0.70"
    ],
    "threshold_violations": {
        "recall": {
            "score": 0.5,
            "threshold": 0.7,
            "violation": 0.2
        }
    }
}
```

## Test Cases

The framework includes three test cases demonstrating:

1. **Correct Answer** (`tests/test_cases/correct_answer.json`)
   - All facts from context
   - Should pass evaluation

2. **Hallucinated Answer** (`tests/test_cases/hallucinated_answer.json`)
   - Adds information not in context
   - Should fail with hallucination detection

3. **Partial Coverage** (`tests/test_cases/partial_coverage.json`)
   - Missing important information from context
   - Should fail due to low recall

Run tests:
```bash
python run.py --test
```

## Configuration

See `config.yaml` for:
- Evaluation thresholds
- Model configuration
- Prompt customization
- Strict mode settings

## Integration

This framework is designed to be reusable across projects. Import from `shared.evaluation` and use `EnhancedEvaluator` for hard pass/fail decisions.

### Integration Example

```python
# In your RAG system
from rag_evaluation_framework.src.enhanced_evaluator import EnhancedEvaluator

# After generating answer
report = evaluator.evaluate(question, context, answer, prompt)

if not report.passed:
    # Retry or reject
    handle_failure(report.failure_reasons)
else:
    # Use answer
    return answer
```

## Why This Framework Matters

### For AI Engineers

- **Production-Ready**: Hard pass/fail decisions, not subjective judgments
- **Auditable**: Full evaluation reports with reasoning
- **Consistent**: Deterministic evaluation with temperature=0

### For Product Teams

- **Reliability**: Answers meet quality thresholds before reaching users
- **Transparency**: Clear failure reasons for debugging
- **Improvement**: Actionable feedback for model fine-tuning

### For Business

- **Risk Mitigation**: Prevents incorrect information from reaching users
- **Compliance**: Audit trail of evaluation decisions
- **Quality Assurance**: Measurable quality metrics

## Technical Details

### Evaluation Metrics

1. **Correctness** (threshold: 0.8)
   - Factual accuracy
   - All claims verifiable against context

2. **Relevance** (threshold: 0.8)
   - How well answer addresses question
   - Focus on what was asked

3. **Recall** (threshold: 0.7)
   - Coverage of relevant context
   - Should use all relevant information

4. **Evidence Quality** (threshold: 0.75)
   - Quality of evidence cited
   - Specific references preferred

### Hard Pass/Fail Logic

```python
passed = True

# Check 1: Hallucination
if hallucination_detected:
    passed = False

# Check 2: Thresholds
for metric, threshold in thresholds.items():
    if score < threshold:
        passed = False

# No partial success
return EvaluationReport(passed=passed, ...)
```

## Best Practices

1. **Use Strict Mode**: Always enable strict_mode for production
2. **Set Appropriate Thresholds**: Balance between too strict and too lenient
3. **Monitor Failure Rates**: Track which metrics fail most often
4. **Review Failure Reasons**: Use failure reasons to improve prompts
5. **Version Control Prompts**: Track prompt changes and their impact

## Limitations

1. **LLM Dependency**: Requires LLM API access (cost and latency)
2. **Subjectivity**: Some evaluation criteria are inherently subjective
3. **Context Length**: Very long contexts may be truncated
4. **Language**: Optimized for English, may need adaptation for other languages

## Future Enhancements

- [ ] Rule-based pre-checks for obvious failures
- [ ] Caching for repeated evaluations
- [ ] Multi-model evaluation (consensus)
- [ ] Fine-tuned evaluation models
- [ ] Automated threshold tuning

## License

See parent monorepo LICENSE file.
