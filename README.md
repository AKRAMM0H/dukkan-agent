# Dukkan agent — NTI Agentic AI Developer Program

One codebase that grows every session: a support and operations agent for **Dukkan**, a fictional Egyptian online store. Customers write in English, Arabic, Egyptian dialect and Franco-Arabic. All data in this repository is synthetic.

Delivered by VOIS for NTI Egypt.

## Quick start

```bash
git clone <your team repository URL>
cd dukkan-agent
python3.11 -m venv .venv          # Windows: py -3.11 -m venv .venv
source .venv/bin/activate         # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # Windows: copy .env.example .env
# open .env and paste your own keys
python check_setup.py
adk web agents
```

Open the address `adk web` prints, then pick an agent from the list.

## What's where

| Path | What it is |
| --- | --- |
| `agents/` | One folder per ADK agent. `adk web agents` lists them. |
| `agents/dukkan_greeter/` | Lab 1a: first agent, no tools |
| `agents/dukkan_extractor/` | Lab 1b: structured extraction from mixed-language messages |
| `agents/dukkan_support/` | Lab 1c: support agent with tools and confirmed tickets |
| `dukkan/` | Shared code: config, read-only data helpers, test helpers |
| `data/` | Synthetic store data: `orders.db`, policies (EN/AR), 60 customer messages |
| `scripts/` | Rebuild the synthetic data |
| `tests/` | `pytest` tests that run without API keys (a scripted model stands in) |
| `docs/` | Lab worksheets and your notes |
| `check_setup.py` | Checks your laptop before the first lab |
| `run_extraction.py` | Lab 1b: scores the extractor on 12 labelled messages |

## Branches

Every lab has a start branch and a solution branch. If you fall behind, check out the solution branch of the last lab and continue from there.

| Lab | Start | Solution |
| --- | --- | --- |
| 1a — first ADK agent on two models | `lab-1a-start` | `lab-1a-start` (the agent is ready; you fill the model-selection sheet) |
| 1b — structured output | `lab-1b-start` | `lab-1b-solution` |
| 1c — tools and confirmation | `lab-1c-start` | `lab-1c-solution` |

`main` always holds the latest official solution.

## Models

Set `DUKKAN_MODEL` in `.env`:

| Provider | Example value |
| --- | --- |
| Gemini (Google AI Studio) | `gemini-flash-latest`, or a fixed version such as `gemini-3.5-flash` |
| Groq | `groq/openai/gpt-oss-20b` |
| OpenRouter | `openrouter/<model id>` |
| Ollama (local, offline) | `ollama_chat/<model>` |

Anything that isn't a Gemini model is reached through LiteLLM (`dukkan/config.py`).

## Tests

```bash
pytest
```

The tests use a scripted model, so they run without keys or network access. They check tools, data and agent wiring, including that a ticket is only written after the customer confirms. To try an agent on a real model, use `adk web agents` or `python run_extraction.py`.

## Safety rules for this repository

- Keys live only in `.env`. Never commit `.env`. If a key is ever committed, rotate it at the provider.
- Synthetic or public data only. Never real customer, NTI or VOIS data.
- Tools get the narrowest access they need. Anything that sends, deletes or changes records needs human approval.
- Every agent has a step limit (`ADK_MAX_LLM_CALLS` in `.env`).
