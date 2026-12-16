# NLP Search Agent

A learning project that uses a Groq language model and Tavily web search to answer user questions.

## Project files

- `searchAgent.py` - command-line search agent
- `.env` - private API keys; do not upload this file
- `requirements.txt` - required Python packages

## Setup

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Add `GROQ_API_KEY` and `TAVILY_API_KEY` to `.env`, then run:

```powershell
python searchAgent.py
```

For educational use.

## Local text generation

- `text_generation.py` - runs the Hugging Face text-generation model locally.

Run it with:

```powershell
python text_generation.py
```

## Streamlit interface

The interface provides local text generation and web search.

Run the app with:

```powershell
streamlit run app.py
```

## Live app

[Open the NLP Search Agent](https://nlpagentproject-bvox7mdihjjsb99appsbrms.streamlit.app/)

