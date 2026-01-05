# Monorepo Project Structure

Complete directory structure for the AI Projects Monorepo.

```
monorepo/
├── README.md                          # Root README
├── requirements.txt                   # Root dependencies
├── config.yaml                        # Root configuration
├── .gitignore                         # Git ignore rules
├── PROJECT_STRUCTURE.md               # This file
│
├── shared/                            # Shared core modules
│   ├── __init__.py
│   ├── retrieval/                     # RAG retrieval components
│   │   ├── __init__.py
│   │   ├── chunker.py                 # Document chunking
│   │   ├── vector_store.py            # Vector database abstraction
│   │   └── retriever.py               # High-level retriever
│   ├── evaluation/                    # LLM evaluation framework
│   │   ├── __init__.py
│   │   ├── evaluator.py               # LLM-as-a-Judge evaluator
│   │   └── prompts.py                 # Evaluation prompts
│   ├── agents/                        # Agent base classes
│   │   ├── __init__.py
│   │   ├── base_agent.py              # Base agent class
│   │   └── manager_agent.py           # Manager/orchestrator agent
│   └── utils/                         # Common utilities
│       ├── __init__.py
│       ├── logging.py                 # Logging setup
│       └── config.py                  # Config loading
│
├── agentic_legal_secretary/          # Flagship project
│   ├── README.md                      # Project README
│   ├── requirements.txt               # Project dependencies
│   ├── config.yaml                    # Project configuration
│   ├── run.py                         # Entry point
│   ├── src/                           # Source code
│   │   ├── __init__.py
│   │   └── agents.py                  # Specialized agents
│   └── diagrams/                      # Architecture diagrams
│       └── README.md
│
├── rag_evaluation_framework/          # Evaluation framework
│   ├── README.md                      # Project README
│   ├── requirements.txt               # Project dependencies
│   ├── config.yaml                    # Project configuration
│   ├── run.py                         # Entry point
│   ├── evaluation_prompt.txt          # Evaluation prompt template
│   ├── tests/                         # Test cases
│   │   ├── __init__.py
│   │   └── test_cases/                # Example test cases
│   │       ├── example_1.json
│   │       └── example_2.json
│   └── diagrams/                      # Diagrams
│       └── README.md
│
└── ai_workflow_automation/            # Workflow automation
    ├── README.md                      # Project README
    ├── requirements.txt               # Project dependencies
    ├── config.yaml                    # Project configuration
    ├── run.py                         # Entry point
    ├── src/                           # Source code
    │   ├── __init__.py
    │   ├── workflow_engine.py         # Workflow state machine
    │   └── agents.py                  # Workflow agents
    └── diagrams/                      # Diagrams
        └── README.md
```

## Key Features

### Shared Modules
- **retrieval**: Reusable RAG components (chunking, vector store, retriever)
- **evaluation**: LLM evaluation framework with strict thresholds
- **agents**: Base agent classes and manager agent
- **utils**: Common utilities (logging, config)

### Projects
1. **agentic_legal_secretary**: Production-grade agentic system
2. **rag_evaluation_framework**: Reusable evaluation framework
3. **ai_workflow_automation**: Workflow automation with state machine

## Usage

Each project can be run independently:
```bash
cd agentic_legal_secretary
python run.py
```

All projects share core modules from `shared/` for consistency.

