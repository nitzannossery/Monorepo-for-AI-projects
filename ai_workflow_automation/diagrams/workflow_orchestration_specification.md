# AI Workflow Automation - Workflow Orchestration Diagram Specification

## Diagram Title
**AI Workflow Automation - Orchestration Architecture**

## Diagram Subtitle
Intent-driven workflow automation with state machine and agent coordination

## Diagram Type
Flowchart (Left-to-Right with State Machine)

## Nodes (Components)

### 1. User Request
- **Type**: Rectangle (Rounded)
- **Label**: "User Request\n(Email/Message)"
- **Color**: Light Blue (#E3F2FD)
- **Position**: Left

### 2. WorkflowOrchestrator
- **Type**: Rectangle
- **Label**: "WorkflowOrchestrator\n(State Management)"
- **Color**: Light Green (#C8E6C9)
- **Position**: Center-left

### 3. IntentAgent
- **Type**: Rectangle
- **Label**: "IntentAgent\n(Classification)"
- **Color**: Light Yellow (#FFF9C4)
- **Position**: Top-center

### 4. PlannerAgent
- **Type**: Rectangle
- **Label**: "PlannerAgent\n(Planning)"
- **Color**: Light Orange (#FFE0B2)
- **Position**: Center-right (top)

### 5. ExecutionAgent
- **Type**: Rectangle
- **Label**: "ExecutionAgent\n(Step Execution)"
- **Color**: Light Purple (#E1BEE7)
- **Position**: Center-right (middle)

### 6. EvaluationAgent
- **Type**: Rectangle
- **Label**: "EvaluationAgent\n(Output Validation)"
- **Color**: Light Red (#FFCDD2)
- **Position**: Bottom-center

### 7. WorkflowEngine
- **Type**: Rectangle (with state icon)
- **Label**: "WorkflowEngine\n(State Machine)"
- **Color**: Light Gray (#E0E0E0)
- **Position**: Bottom-left

### 8. Success Response
- **Type**: Rectangle (Rounded)
- **Label**: "✅ Success Response\n(Structured Output)"
- **Color**: Green (#4CAF50)
- **Position**: Right

### 9. Failure Response
- **Type**: Rectangle (Rounded)
- **Label**: "❌ Failure Response\n(Error Details)"
- **Color**: Red (#F44336)
- **Position**: Right (below Success)

## State Machine Nodes (Separate Section)

### States (Small Rectangles)
1. **PENDING** - Light Gray
2. **CLASSIFYING** - Light Yellow
3. **PLANNING** - Light Orange
4. **EXECUTING** - Light Purple
5. **EVALUATING** - Light Red
6. **COMPLETED** - Green
7. **FAILED** - Red

## Edges (Connections)

### Main Flow
1. **User Request → WorkflowOrchestrator**
   - Label: "Process request"
   - Arrow: → (solid, black)
   - Style: Thick

### Intent Classification Flow
2. **WorkflowOrchestrator → IntentAgent**
   - Label: "Classify intent"
   - Arrow: → (solid, yellow)
   - State: "CLASSIFYING"

3. **IntentAgent → WorkflowOrchestrator**
   - Label: "Intent + Confidence"
   - Arrow: ← (solid, yellow)

### Planning Flow
4. **WorkflowOrchestrator → PlannerAgent**
   - Label: "Create plan"
   - Arrow: → (solid, orange)
   - State: "PLANNING"

5. **PlannerAgent → WorkflowOrchestrator**
   - Label: "Structured plan\n(steps array)"
   - Arrow: ← (solid, orange)

### Execution Flow
6. **WorkflowOrchestrator → ExecutionAgent**
   - Label: "Execute steps"
   - Arrow: → (solid, purple)
   - State: "EXECUTING"

7. **ExecutionAgent → WorkflowEngine**
   - Label: "Update state"
   - Arrow: → (dashed, gray)

8. **ExecutionAgent → WorkflowOrchestrator**
   - Label: "Execution results"
   - Arrow: ← (solid, purple)

### Evaluation Flow
9. **WorkflowOrchestrator → EvaluationAgent**
   - Label: "Validate output"
   - Arrow: → (solid, red)
   - State: "EVALUATING"

10. **EvaluationAgent → WorkflowOrchestrator**
    - Label: "Evaluation result"
    - Arrow: ← (solid, red)

### State Management
11. **WorkflowOrchestrator → WorkflowEngine**
    - Label: "State transitions"
    - Arrow: ↔ (dashed, gray)
    - Bidirectional

### Output Flow
12. **WorkflowOrchestrator → Success Response**
    - Label: "All steps passed"
    - Arrow: → (solid, green)
    - Condition: "If evaluation passes"
    - State: "COMPLETED"
    - Style: Thick

13. **WorkflowOrchestrator → Failure Response**
    - Label: "Error or evaluation failed"
    - Arrow: → (solid, red)
    - Condition: "If any step fails"
    - State: "FAILED"
    - Style: Thick

## State Machine Flow (Separate Diagram or Section)

### State Transitions
1. **PENDING → CLASSIFYING**
   - Trigger: "Request received"
   
2. **CLASSIFYING → PLANNING**
   - Trigger: "Intent classified"
   - Condition: "If intent classification succeeds"
   
3. **CLASSIFYING → FAILED**
   - Trigger: "Intent classification fails"
   - Condition: "If intent classification fails"
   
4. **PLANNING → EXECUTING**
   - Trigger: "Plan created"
   - Condition: "If planning succeeds"
   
5. **PLANNING → FAILED**
   - Trigger: "Planning fails"
   - Condition: "If planning fails"
   
6. **EXECUTING → EVALUATING**
   - Trigger: "Steps executed"
   - Condition: "If execution succeeds"
   
7. **EXECUTING → FAILED**
   - Trigger: "Execution fails"
   - Condition: "If execution fails"
   
8. **EVALUATING → COMPLETED**
   - Trigger: "Evaluation passes"
   - Condition: "If evaluation succeeds"
   
9. **EVALUATING → FAILED**
   - Trigger: "Evaluation fails"
   - Condition: "If evaluation fails"

## Swimlanes (Optional)

### Horizontal Swimlanes
1. **User Layer** (Top)
   - User Request

2. **Orchestration Layer** (Middle-top)
   - WorkflowOrchestrator, WorkflowEngine

3. **Agent Layer** (Middle)
   - IntentAgent, PlannerAgent, ExecutionAgent, EvaluationAgent

4. **Output Layer** (Bottom)
   - Success Response, Failure Response

## Notes and Annotations

### Note 1: Orchestration vs Chatbot
- **Position**: Near WorkflowOrchestrator
- **Text**: "This is orchestration, not conversation.\nExecutes structured workflows, not chat."

### Note 2: State Machine
- **Position**: Near WorkflowEngine
- **Text**: "State transitions are validated.\nInvalid transitions are rejected."

### Note 3: Mock Execution
- **Position**: Near ExecutionAgent
- **Text**: "ExecutionAgent supports mock mode\nfor testing without real actions."

### Note 4: Structured Outputs
- **Position**: Near Success Response
- **Text**: "All outputs are structured JSON.\nNo free-form text in critical paths."

## Layout Suggestions

- **Left Column**: User Request, WorkflowOrchestrator, WorkflowEngine
- **Center Column**: IntentAgent, PlannerAgent, ExecutionAgent
- **Right Column**: EvaluationAgent, Success/Failure Responses
- **State Machine**: Separate section or overlay

## Color Scheme
- **User/External**: Light Blue
- **Orchestration**: Light Green
- **Intent**: Light Yellow
- **Planning**: Light Orange
- **Execution**: Light Purple
- **Evaluation**: Light Red
- **State Machine**: Light Gray
- **Success**: Green
- **Failure**: Red

## Workflow Types (Optional Side Panel)

### Workflow Categories
1. **Legal Workflows**
   - Document processing
   - Contract analysis
   - Case research

2. **Finance Workflows**
   - Report generation
   - Data analysis
   - Compliance checks

3. **Operations Workflows**
   - Document routing
   - Data entry
   - Quality checks

## Additional Elements

### Error Handling Path
- **Position**: From any agent back to WorkflowOrchestrator
- **Label**: "Error"
- **Style**: Dashed, red
- **Note**: "Errors trigger state transition to FAILED"

### Retry Logic (Optional)
- **Position**: From Failure Response back to ExecutionAgent
- **Label**: "Retry (if configured)"
- **Style**: Dotted, gray
- **Note**: "Not automatic - requires configuration"

