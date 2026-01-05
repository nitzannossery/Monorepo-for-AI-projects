# Agentic Legal Secretary - Architecture Diagram Specification

## Diagram Title
**Agentic AI System Architecture - Legal Secretary**

## Diagram Subtitle
Production-grade agentic system with hierarchical RAG and strict evaluation

## Diagram Type
Flowchart (Left-to-Right)

## Nodes (Components)

### 1. User
- **Type**: Rectangle (Rounded)
- **Label**: "User"
- **Color**: Light Blue (#E3F2FD)
- **Position**: Left side

### 2. ManagerAgent
- **Type**: Rectangle
- **Label**: "LegalSecretaryManagerAgent\n(Orchestration)"
- **Color**: Light Green (#C8E6C9)
- **Position**: Center-left

### 3. RetrievalAgent
- **Type**: Rectangle
- **Label**: "RetrievalAgent\n(Hierarchical RAG)"
- **Color**: Light Yellow (#FFF9C4)
- **Position**: Top-center

### 4. Vector Database
- **Type**: Cylinder (Database)
- **Label**: "Vector Database\n(ChromaDB)"
- **Color**: Light Gray (#E0E0E0)
- **Position**: Top-right

### 5. SummarizationAgent
- **Type**: Rectangle
- **Label**: "SummarizationAgent\n(Document Summary)"
- **Color**: Light Orange (#FFE0B2)
- **Position**: Center-right (top)

### 6. PrecisionAgent
- **Type**: Rectangle
- **Label**: "PrecisionAgent\n(Timeline & Facts)"
- **Color**: Light Orange (#FFE0B2)
- **Position**: Center-right (middle)

### 7. EvaluationAgent
- **Type**: Rectangle
- **Label**: "EvaluationAgent\n(LLM-as-a-Judge)"
- **Color**: Light Red (#FFCDD2)
- **Position**: Bottom-center

### 8. Document Store
- **Type**: Rectangle (with document icon)
- **Label**: "Document Store"
- **Color**: Light Gray (#E0E0E0)
- **Position**: Top-right (above Vector DB)

## Edges (Connections)

### Request Flow
1. **User → ManagerAgent**
   - Label: "Query"
   - Arrow: → (solid, black)
   - Style: Thick

### Retrieval Flow
2. **ManagerAgent → RetrievalAgent**
   - Label: "Retrieve context"
   - Arrow: → (solid, blue)
   
3. **RetrievalAgent → Vector Database**
   - Label: "Search embeddings"
   - Arrow: → (solid, blue)
   
4. **Vector Database → RetrievalAgent**
   - Label: "Relevant chunks"
   - Arrow: ← (dashed, blue)
   
5. **RetrievalAgent → ManagerAgent**
   - Label: "Retrieved context"
   - Arrow: ← (solid, blue)

### Specialized Agent Flow
6. **ManagerAgent → SummarizationAgent**
   - Label: "Summarize"
   - Arrow: → (solid, green)
   - Condition: "If summarization needed"
   
7. **ManagerAgent → PrecisionAgent**
   - Label: "Extract facts"
   - Arrow: → (solid, green)
   - Condition: "If extraction needed"

### Evaluation Flow
8. **SummarizationAgent → EvaluationAgent**
   - Label: "Answer"
   - Arrow: → (solid, red)
   
9. **PrecisionAgent → EvaluationAgent**
   - Label: "Answer"
   - Arrow: → (solid, red)
   
10. **EvaluationAgent → ManagerAgent**
    - Label: "Pass/Fail"
    - Arrow: ← (solid, red)
    - Style: Thick if fail, normal if pass

### Final Response
11. **ManagerAgent → User**
    - Label: "Final Answer"
    - Arrow: → (solid, black)
    - Style: Thick
    - Condition: "If evaluation passes"

12. **ManagerAgent → User**
    - Label: "Explicit Failure"
    - Arrow: → (dashed, red)
    - Condition: "If evaluation fails after retry"

### Data Flow
13. **Document Store → Vector Database**
    - Label: "Index documents"
    - Arrow: → (dotted, gray)
    - Note: "Background process"

## Swimlanes (Optional)

### Horizontal Swimlanes
1. **User Layer** (Top)
   - User

2. **Orchestration Layer** (Middle)
   - ManagerAgent

3. **Specialized Agents Layer** (Middle)
   - RetrievalAgent, SummarizationAgent, PrecisionAgent

4. **Data Layer** (Bottom)
   - Vector Database, Document Store

5. **Evaluation Layer** (Bottom)
   - EvaluationAgent

## Notes and Annotations

### Note 1: No-Hallucination Policy
- **Position**: Near SummarizationAgent and PrecisionAgent
- **Text**: "All agents use ONLY retrieved context. No information added."

### Note 2: Retry Logic
- **Position**: Near EvaluationAgent
- **Text**: "One retry allowed with same context if evaluation fails"

### Note 3: Hard Thresholds
- **Position**: Near EvaluationAgent
- **Text**: "Thresholds: Correctness 0.8, Relevance 0.8, Recall 0.7, Evidence 0.75"

## Layout Suggestions

- **Left Column**: User, ManagerAgent
- **Center Column**: RetrievalAgent, Specialized Agents
- **Right Column**: Vector Database, Document Store
- **Bottom Row**: EvaluationAgent

## Color Scheme
- **User/External**: Light Blue
- **Orchestration**: Light Green
- **Retrieval**: Light Yellow
- **Specialized Agents**: Light Orange
- **Evaluation**: Light Red
- **Data Storage**: Light Gray

## Additional Elements

### Decision Diamond (Optional)
- **Position**: Between ManagerAgent and Specialized Agents
- **Label**: "Agent Selection"
- **Options**: "Summarization" / "Precision"

### Retry Loop (Optional)
- **Position**: From EvaluationAgent back to Specialized Agents
- **Label**: "Retry (max 1)"
- **Style**: Dashed, red

