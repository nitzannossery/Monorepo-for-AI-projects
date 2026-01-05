# RAG Evaluation Framework - Evaluation Flow Diagram Specification

## Diagram Title
**RAG Evaluation Framework - Evaluation Process Flow**

## Diagram Subtitle
LLM-as-a-Judge evaluation with strict thresholds and hallucination detection

## Diagram Type
Flowchart (Top-to-Bottom)

## Nodes (Components)

### 1. Input
- **Type**: Rectangle (Rounded)
- **Label**: "Input:\nQuestion\nContext\nAnswer"
- **Color**: Light Blue (#E3F2FD)
- **Position**: Top

### 2. Enhanced Evaluator
- **Type**: Rectangle
- **Label**: "EnhancedEvaluator\n(Hard Pass/Fail)"
- **Color**: Light Green (#C8E6C9)
- **Position**: Top-center

### 3. Base Evaluator
- **Type**: Rectangle
- **Label**: "Base Evaluator\n(LLM-as-a-Judge)"
- **Color**: Light Yellow (#FFF9C4)
- **Position**: Center

### 4. LLM (GPT-4)
- **Type**: Rectangle (Rounded)
- **Label**: "LLM\n(GPT-4)"
- **Color**: Light Purple (#E1BEE7)
- **Position**: Right-center

### 5. Evaluation Prompt
- **Type**: Rectangle (with document icon)
- **Label**: "Evaluation Prompt\n(Strict JSON)"
- **Color**: Light Gray (#E0E0E0)
- **Position**: Left-center

### 6. Threshold Checker
- **Type**: Diamond (Decision)
- **Label**: "Threshold\nChecker"
- **Color**: Light Orange (#FFE0B2)
- **Position**: Bottom-center

### 7. Hallucination Detector
- **Type**: Diamond (Decision)
- **Label**: "Hallucination\nDetector"
- **Color**: Light Red (#FFCDD2)
- **Position**: Bottom-left

### 8. EvaluationReport Generator
- **Type**: Rectangle
- **Label**: "EvaluationReport\nGenerator"
- **Color**: Light Green (#C8E6C9)
- **Position**: Bottom

### 9. Pass Output
- **Type**: Rectangle (Rounded)
- **Label**: "✅ PASS\nEvaluationReport"
- **Color**: Green (#4CAF50)
- **Position**: Bottom-left

### 10. Fail Output
- **Type**: Rectangle (Rounded)
- **Label**: "❌ FAIL\nEvaluationReport\n+ Failure Reasons"
- **Color**: Red (#F44336)
- **Position**: Bottom-right

## Edges (Connections)

### Input Flow
1. **Input → Enhanced Evaluator**
   - Label: "Question, Context, Answer"
   - Arrow: → (solid, black)
   - Style: Thick

### Evaluation Flow
2. **Enhanced Evaluator → Base Evaluator**
   - Label: "Evaluate"
   - Arrow: → (solid, blue)

3. **Base Evaluator → Evaluation Prompt**
   - Label: "Load prompt"
   - Arrow: → (dashed, gray)

4. **Base Evaluator → LLM**
   - Label: "Format prompt\n+ Call API"
   - Arrow: → (solid, purple)

5. **LLM → Base Evaluator**
   - Label: "JSON response"
   - Arrow: ← (solid, purple)

6. **Base Evaluator → Enhanced Evaluator**
   - Label: "EvaluationResult"
   - Arrow: ← (solid, blue)

### Validation Flow
7. **Enhanced Evaluator → Hallucination Detector**
   - Label: "Check hallucination"
   - Arrow: → (solid, red)

8. **Hallucination Detector → Threshold Checker**
   - Label: "No hallucination"
   - Arrow: → (solid, green)
   - Condition: "If no hallucination"

9. **Hallucination Detector → EvaluationReport Generator**
   - Label: "Hallucination detected"
   - Arrow: → (solid, red)
   - Condition: "If hallucination"
   - Style: Thick

10. **Threshold Checker → EvaluationReport Generator**
    - Label: "Check thresholds"
    - Arrow: → (solid, orange)

### Output Flow
11. **EvaluationReport Generator → Pass Output**
    - Label: "All checks pass"
    - Arrow: → (solid, green)
    - Condition: "If passed"
    - Style: Thick

12. **EvaluationReport Generator → Fail Output**
    - Label: "Threshold violation\nor hallucination"
    - Arrow: → (solid, red)
    - Condition: "If failed"
    - Style: Thick

## Swimlanes (Optional)

### Vertical Swimlanes
1. **Input Layer** (Left)
   - Input

2. **Evaluation Layer** (Center)
   - Enhanced Evaluator, Base Evaluator, LLM

3. **Validation Layer** (Right)
   - Hallucination Detector, Threshold Checker

4. **Output Layer** (Bottom)
   - EvaluationReport Generator, Pass/Fail Outputs

## Notes and Annotations

### Note 1: Strict JSON Output
- **Position**: Near Evaluation Prompt
- **Text**: "Prompt enforces strict JSON output. No free-form text."

### Note 2: Hard Thresholds
- **Position**: Near Threshold Checker
- **Text**: "Thresholds enforced in code:\n- Correctness: 0.8\n- Relevance: 0.8\n- Recall: 0.7\n- Evidence: 0.75"

### Note 3: No Partial Success
- **Position**: Near EvaluationReport Generator
- **Text**: "Binary decision: PASS or FAIL. No partial success."

### Note 4: Hallucination Priority
- **Position**: Near Hallucination Detector
- **Text**: "Any hallucination = automatic FAIL, regardless of scores."

## Layout Suggestions

- **Top Row**: Input, Enhanced Evaluator
- **Middle Row**: Base Evaluator, LLM, Evaluation Prompt
- **Bottom Row**: Hallucination Detector, Threshold Checker, EvaluationReport Generator
- **Output Row**: Pass Output, Fail Output

## Color Scheme
- **Input**: Light Blue
- **Orchestration**: Light Green
- **Evaluation**: Light Yellow
- **LLM**: Light Purple
- **Validation**: Light Orange/Red
- **Output**: Green (Pass) / Red (Fail)

## Metrics Display (Optional)

### Score Display Box
- **Position**: Near Threshold Checker
- **Label**: "Scores:\n- Correctness: X.XX\n- Relevance: X.XX\n- Recall: X.XX\n- Evidence: X.XX"
- **Color**: Light Yellow

## Additional Elements

### Feedback Loop (Optional)
- **Position**: From Fail Output back to Input
- **Label**: "Retry with improved answer"
- **Style**: Dashed, gray
- **Note**: "Not automatic - requires user intervention"

