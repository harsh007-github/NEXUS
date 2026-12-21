# Orchestrator Agent

A multi-agent research pipeline using **LangChain**, **Pydantic**, and **NVIDIA AI Endpoints** that researches a query, summarizes the findings, and fact-checks the output.

## Pipeline

1. **`SearchAgent`** — Researches the query and returns detailed notes + sources (`SearchOutput`).
2. **`SummarizerAgent`** — Condenses the notes into a concise summary (`SummarizerOutput`).
3. **`FactCheckAgent`** — Verifies the summary and returns a confidence score (0–10), reasoning, and `final_summary` (`FactCheckOutput`).

## Structure

```text
Orchestrator Agent/
├── main.py
├── Agents/
│   ├── __init__.py
│   ├── ResearchOrchestrator.py
│   ├── SearchAgent.py
│   ├── SummarizerAgent.py
│   ├── FactCheckAgent.py
│   ├── llm.py
│   └── models.py
└── README.md
```

## Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install langchain-core langchain-nvidia-ai-endpoints pydantic
$env:NVIDIA_API_KEY="your-api-key-here"
```

## Run

```powershell
python main.py
```

Edit `query` in `main.py` to change the research prompt.