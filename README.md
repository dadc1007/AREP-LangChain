# Repository 1 - LangChain LLM Chain Tutorial

This repository contains a basic implementation inspired by the LangChain Quickstart tutorial, using Groq as the LLM provider.

## 1) Project architecture

### Components

- `src/main.py`: Entry point that builds and runs a simple LLM chain.
- `ChatPromptTemplate`: Defines system and human prompt structure.
- `ChatGroq`: Groq chat model wrapper (default: `llama-3.3-70b-versatile`).
- `StrOutputParser`: Converts model output to plain text.

### Flow

1. Load environment variables.
2. Create prompt template.
3. Initialize Groq model.
4. Compose chain (`prompt | llm | parser`).
5. Run example questions and print answers.

## 2) Setup and execution

### Prerequisites

- Python 3.10+
- Groq API key

### Installation

```bash
python -m venv .venv

.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Create an API key at: https://console.groq.com/keys

### Configuration (.env)

`.env` is required for API access.

Use `.env.example` as template and create `.env`:

```bash
copy .env.example .env
```

Then edit `.env` with your key:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

### Run

```bash
# Run app
python src/main.py
```

## 3) Troubleshooting

- `Could not generate a response with Groq model`
  - Verify `GROQ_API_KEY` is set correctly in `.env`.
  - Check that `GROQ_MODEL` is valid for your account.
- Slow first response
  - Temporary network or provider latency can happen.

## 4) Output quality note

- Responses can contain incorrect, outdated, or hallucinated information.
- This can happen with both local and cloud models depending on model size and prompt quality.
- Always verify important facts with reliable sources before using the answer in academic or professional contexts.

## 5) Example output

```text
=== LangChain LLM Chain Demo ===

Q: What is LangChain and when should I use it?
A: LangChain is a framework to build LLM applications...
```

## 6) Evidence (screenshots)

![evidence](assets/image.png)

## 7) Tutorial reference

- LangChain Quickstart: https://docs.langchain.com/oss/python/langchain/quickstart
