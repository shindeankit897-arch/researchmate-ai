<<<<<<< HEAD
# ResearchMate AI

A command-line multi-tool research assistant powered by the OpenAI Responses API.

## Features

- Uses an OpenAI model to reason about research questions.
- Calls a Wikipedia article lookup tool when useful.
- Calls a safe arithmetic calculator tool when useful.
- Supports multiple tool calls in an iterative agent loop (up to five iterations).

## Requirements

- Python 3.10+
- An OpenAI API key

## Setup

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a local `.env` file from the example:

**Windows PowerShell**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux**
```bash
cp .env.example .env
```

Add your API key to `.env`. Never commit `.env` or share your API key.

## Run

```bash
python main.py
```

Enter a research question when prompted.

## Project structure

```text
researchmate-ai/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── tools/
    ├── __init__.py
    ├── calculator.py
    └── wikipedia_search.py
```

## Security notes

- `.env`, virtual environments, Python bytecode and cache directories are excluded from version control.
- The calculator parses expressions with Python's AST and permits only explicitly listed arithmetic operations.
- Wikipedia results are returned as source-linked summaries.
=======
# researchmate-ai
An AI-powered research agent built with Python and OpenAI's Responses API. Features intelligent tool calling, Wikipedia search, calculator integration, and multi-step execution to research questions, retrieve information, and perform tasks autonomously.
>>>>>>> 4e2923b10a1e7925183fefed9e4a57df5a9fb16e
