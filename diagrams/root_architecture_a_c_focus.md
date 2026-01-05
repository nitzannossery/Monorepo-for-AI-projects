# Root Architecture Diagram - Cost & Compliance Focus

## Diagram Title
**Production AI Architecture: Cost-Aware + Compliance-Ready Design**

## Diagram Subtitle
Architectural layers emphasizing cost control, auditability, and regulatory compliance

## Diagram Type
Layered Architecture (Left-to-Right Flow)

---

## Layers (Top to Bottom)

### Layer 1: User / Client
- **Position**: Far left
- **Color**: Light Blue (#E3F2FD)
- **Nodes**:
  - User Request (Rectangle, Rounded)

### Layer 2: Agentic Orchestration Layer
- **Position**: Center-left
- **Color**: Light Green (#C8E6C9)
- **Nodes**:
  - ManagerAgent (Rectangle)
  - IntentAgent (Rectangle, smaller)
  - PlannerAgent (Rectangle, smaller)

### Layer 3: Retrieval & Knowledge Layer
- **Position**: Center
- **Color**: Light Yellow (#FFF9C4)
- **Nodes**:
  - RetrievalAgent (Rectangle)
  - Vector Database (Cylinder)
  - Document Store (Rectangle with document icon)

### Layer 4: Specialized Agents Layer
- **Position**: Center-right
- **Color**: Light Orange (#FFE0B2)
- **Nodes**:
  - SummarizationAgent (Rectangle)
  - PrecisionAgent (Rectangle)

### Layer 5: Evaluation & Guardrails Layer
- **Position**: Bottom-center
- **Color**: Light Red (#FFCDD2)
- **Nodes**:
  - EvaluationAgent (Rectangle)
  - Cost Gate (Diamond, Decision)
  - Compliance Gate (Diamond, Decision)

### Layer 6: External Tools / Storage
- **Position**: Far right
- **Color**: Light Gray (#E0E0E0)
- **Nodes**:
  - Audit Log (Rectangle with lock icon)
  - Metrics Dashboard (Rectangle with chart icon)

---

## Nodes (Detailed)

### 1. User Request
- **Type**: Rectangle (Rounded)
- **Label**: "User Request"
- **Color**: Light Blue (#E3F2FD)
- **Position**: Left, top

### 2. ManagerAgent
- **Type**: Rectangle
- **Label**: "ManagerAgent\n(Orchestration)"
- **Color**: Light Green (#C8E6C9)
- **Position**: Center-left, top
- **Note**: "Bounded retries\nMax 1 retry"

### 3. RetrievalAgent
- **Type**: Rectangle
- **Label**: "RetrievalAgent\n(Retrieval-First Design)"
- **Color**: Light Yellow (#FFF9C4)
- **Position**: Center, top
- **Note**: "Early exit if\nretrieval fails"

### 4. Vector Database
- **Type**: Cylinder (Database)
- **Label**: "Vector Database\n(ChromaDB)"
- **Color**: Light Gray (#E0E0E0)
- **Position**: Center, middle

### 5. Document Store
- **Type**: Rectangle (with document icon)
- **Label**: "Document Store\n(Evidence Sources)"
- **Color**: Light Gray (#E0E0E0)
- **Position**: Center, bottom

### 6. SummarizationAgent
- **Type**: Rectangle
- **Label**: "SummarizationAgent\n(Narrow Context)"
- **Color**: Light Orange (#FFE0B2)
- **Position**: Center-right, top
- **Note**: "Minimal context\nwindow"

### 7. PrecisionAgent
- **Type**: Rectangle
- **Label**: "PrecisionAgent\n(Structured Output)"
- **Color**: Light Orange (#FFE0B2)
- **Position**: Center-right, middle
- **Note**: "JSON only"

### 8. EvaluationAgent
- **Type**: Rectangle
- **Label**: "EvaluationAgent\n(Cost Gate)"
- **Color**: Light Red (#FFCDD2)
- **Position**: Bottom-center, left
- **Note**: "Early rejection\nsaves tokens"

### 9. Cost Gate
- **Type**: Diamond (Decision)
- **Label**: "Cost Gate\n(Reject if fail)"
- **Color**: Light Red (#FFCDD2)
- **Position**: Bottom-center, middle
- **Note**: "No refinement\nloops"

### 10. Compliance Gate
- **Type**: Diamond (Decision)
- **Label**: "Compliance Gate\n(Audit Trail)"
- **Color**: Light Red (#FFCDD2)
- **Position**: Bottom-center, right
- **Note**: "Structured\nmetadata"

### 11. Audit Log
- **Type**: Rectangle (with lock icon)
- **Label**: "Audit Log\n(Full Traceability)"
- **Color**: Light Gray (#E0E0E0)
- **Position**: Right, bottom

### 12. Metrics Dashboard
- **Type**: Rectangle (with chart icon)
- **Label**: "Metrics Dashboard\n(Cost & Quality)"
- **Color**: Light Gray (#E0E0E0)
- **Position**: Right, top

---

## Edges (Connections)

### Main Flow (Left to Right)
1. **User Request → ManagerAgent**
   - Label: "Request"
   - Arrow: → (solid, black, thick)

2. **ManagerAgent → RetrievalAgent**
   - Label: "Retrieve context"
   - Arrow: → (solid, blue)
   - Note: "Retrieval-first"

3. **RetrievalAgent → Vector Database**
   - Label: "Search"
   - Arrow: → (solid, yellow)

4. **Vector Database → RetrievalAgent**
   - Label: "Relevant chunks"
   - Arrow: ← (dashed, yellow)

5. **Document Store → Vector Database**
   - Label: "Index"
   - Arrow: → (dotted, gray)

6. **RetrievalAgent → ManagerAgent**
   - Label: "Context"
   - Arrow: ← (solid, blue)

7. **ManagerAgent → SummarizationAgent**
   - Label: "Summarize"
   - Arrow: → (solid, orange)
   - Condition: "If needed"

8. **ManagerAgent → PrecisionAgent**
   - Label: "Extract"
   - Arrow: → (solid, orange)
   - Condition: "If needed"

### Evaluation Flow (Bottom)
9. **SummarizationAgent → EvaluationAgent**
   - Label: "Answer"
   - Arrow: → (solid, red)

10. **PrecisionAgent → EvaluationAgent**
    - Label: "Answer"
    - Arrow: → (solid, red)

11. **EvaluationAgent → Cost Gate**
    - Label: "Evaluate"
    - Arrow: → (solid, red, thick)

12. **Cost Gate → Compliance Gate**
    - Label: "Pass"
    - Arrow: → (solid, green)
    - Condition: "If passes"

13. **Cost Gate → Audit Log**
    - Label: "Fail"
    - Arrow: → (dashed, red)
    - Condition: "If fails"
    - Note: "Early rejection"

14. **Compliance Gate → Audit Log**
    - Label: "Log"
    - Arrow: → (solid, gray)

15. **Compliance Gate → Metrics Dashboard**
    - Label: "Metrics"
    - Arrow: → (solid, gray)

16. **Compliance Gate → User Request**
    - Label: "Response"
    - Arrow: → (solid, black, thick)
    - Condition: "If passes"

### Retry Flow (Optional, Dashed)
17. **Cost Gate → ManagerAgent**
    - Label: "Retry (max 1)"
    - Arrow: ← (dashed, orange)
    - Condition: "If retry allowed"
    - Note: "Same context"

---

## Annotations per Layer

### Layer 1: User / Client
- **Annotation**: "User requests trigger cost-aware pipeline"

### Layer 2: Agentic Orchestration
- **Annotation**: "Bounded retries (max 1)\nContext-preserving\nNo token expansion"

### Layer 3: Retrieval & Knowledge
- **Annotation**: "Retrieval-first design\nEarly exit on failure\nCheap vector search"

### Layer 4: Specialized Agents
- **Annotation**: "Narrow context windows\nSingle responsibility\nStructured outputs (JSON)"

### Layer 5: Evaluation & Guardrails
- **Annotation**: "Cost gate: Early rejection\nCompliance gate: Audit trail\nDeterministic evaluation"

### Layer 6: External Tools / Storage
- **Annotation**: "Full audit trail\nCost & quality metrics\nRegulatory compliance"

---

## Key Design Elements

### Cost Control Indicators
- **Retrieval-First**: RetrievalAgent before any LLM calls
- **Bounded Retries**: Max 1 retry, same context
- **Early Rejection**: Cost Gate stops failed answers
- **Structured Outputs**: JSON reduces follow-up calls

### Compliance Indicators
- **Evidence-Based**: Document Store → Vector DB → Agents
- **Audit Trail**: All paths lead to Audit Log
- **Deterministic**: EvaluationAgent with hard thresholds
- **Traceable**: Full metadata in structured format

### Visual Hierarchy
- **Thick arrows**: Main user flow
- **Solid arrows**: Normal flow
- **Dashed arrows**: Retry/error flow
- **Dotted arrows**: Background/indexing

---

## Layout Suggestions

### Horizontal Layout (Recommended)
```
[User] → [Orchestration] → [Retrieval] → [Agents] → [Evaluation] → [Storage]
```

### Vertical Layers
1. **Top Row**: User, ManagerAgent, RetrievalAgent, Specialized Agents, Metrics
2. **Middle Row**: Vector DB, Document Store
3. **Bottom Row**: EvaluationAgent, Cost Gate, Compliance Gate, Audit Log

### Swimlanes (Optional)
- **Cost Control Lane**: RetrievalAgent, Cost Gate, Metrics Dashboard
- **Compliance Lane**: EvaluationAgent, Compliance Gate, Audit Log
- **Execution Lane**: ManagerAgent, Specialized Agents

---

## Color Scheme

- **User/External**: Light Blue (#E3F2FD)
- **Orchestration**: Light Green (#C8E6C9)
- **Retrieval**: Light Yellow (#FFF9C4)
- **Specialized Agents**: Light Orange (#FFE0B2)
- **Evaluation/Guardrails**: Light Red (#FFCDD2)
- **Storage/Tools**: Light Gray (#E0E0E0)
- **Success Path**: Green (#4CAF50)
- **Failure Path**: Red (#F44336)

---

## Notes for LinkedIn/GitHub

### Key Messages to Highlight
1. **"Retrieval-First Design"** - Cost control through architecture
2. **"Bounded Retries"** - Predictable costs
3. **"Evaluation Gate"** - Early rejection saves tokens
4. **"Evidence-Based Only"** - Compliance-ready
5. **"Full Audit Trail"** - Regulatory compliance

### Text Overlays (Optional)
- **Top**: "Cost-Aware Architecture"
- **Bottom**: "Compliance-Ready Design"
- **Center**: "Production-Grade AI"

---

## Draw.io Instructions

1. **Create 6 horizontal layers** (swimlanes)
2. **Place nodes** according to positions above
3. **Connect with arrows** following edge list
4. **Add annotations** in each layer
5. **Color code** according to color scheme
6. **Add decision diamonds** for Cost Gate and Compliance Gate
7. **Use thick arrows** for main user flow
8. **Use dashed arrows** for retry/error paths

---

## Export Settings

- **Format**: PNG or SVG (for LinkedIn)
- **Resolution**: 1920x1080 or higher
- **Background**: White or transparent
- **Font**: Arial or similar, size 12-14pt
- **Line width**: 2-3px for main flow, 1-2px for secondary

