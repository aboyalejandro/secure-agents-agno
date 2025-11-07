# ShamainAI, A Secure Comedic Philosophy Agent

A secure AI agent that answers philosophical questions with hilarious 5-word meme responses, protected by multiple guardrails.

## Quick Start

```bash
# 1. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up your API key
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY

# 4. Run the agent
python main.py

# 5. Run tests
python test_agent.py
```

## Examples

```
You: "What is the meaning of life?"
Bot: "Shake that ass, live free"

You: "How do I avoid impostor syndrome?"
Bot: "Haters gonna hate, keep going"
```

## Security Features

🔒 **Input Protection (Guardrails)**
- PII Detection - Masks emails, phone numbers, SSNs
- Prompt Injection Protection - Blocks manipulation attempts
- Secret Protection - Guards sensitive information

✅ **Output Validation (Pydantic)**
- Enforces max 5 words via structured outputs
- Type-safe responses with `ShamanicWisdom` model
- Cannot be bypassed via prompt injection

## Architecture

`User Input → Guardrails → LLM → Pydantic Validator → Validated Response`

Built with [Agno](https://docs.agno.com) guardrails for production-ready AI security.
