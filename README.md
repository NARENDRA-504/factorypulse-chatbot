# FactoryPulse Chatbot

A standalone manufacturing assistant with an animated, responsive chat interface.
Answers come from the included public FactoryPulse knowledge document using FAISS
retrieval, Hugging Face embeddings, and Groq.

## Run locally

Install Python 3.11, then run these commands from the repository root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r rag/project_files/requirements.txt
Copy-Item rag/project_files/.env.example rag/project_files/.env
```

Set `GROQ_API_KEY` in `rag/project_files/.env`, then start the website:

```powershell
python rag/project_files/server.py
```

Open http://localhost:8000. The first answer may take longer while the embedding
model downloads and loads. Press Ctrl+C in the terminal to stop the server.

The included vector index is generated from the public knowledge PDF. Only load
FAISS indexes from trusted sources. To rebuild it:

```powershell
cd rag/project_files
python ingest.py
```

## Publishing

GitHub stores the source code. GitHub Pages alone cannot run this Python backend.
A live deployment needs a Python/container host, the included trusted index,
and `GROQ_API_KEY` configured as a server secret. Use HTTPS, authentication,
and rate limits before exposing the paid chat endpoint publicly.

See [server setup notes](rag/project_files/README.md) for more details.
