# Quick Start Guide

## Setup

1. **Create virtual environment** (Python 3.11+):
```bash
cd monorepo
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**:
```bash
export OPENAI_API_KEY="your-key-here"  # Or use .env file
```

## Running Projects

### Agentic Legal Secretary
```bash
cd agentic_legal_secretary
python run.py
```

### RAG Evaluation Framework
```bash
cd rag_evaluation_framework
python run.py
```

### AI Workflow Automation
```bash
cd ai_workflow_automation
python run.py --request "Process this document"
```

## Project Structure

- `shared/` - Core modules used by all projects
- `agentic_legal_secretary/` - Flagship agentic system
- `rag_evaluation_framework/` - Evaluation framework
- `ai_workflow_automation/` - Workflow automation

## Next Steps

1. Configure each project's `config.yaml`
2. Implement project-specific logic in `src/` directories
3. Add tests in `tests/` directories
4. Create architecture diagrams in `diagrams/` directories

## Development

Each project imports from `shared/`:
```python
from shared.retrieval import Retriever
from shared.evaluation import Evaluator
from shared.agents import BaseAgent
```

