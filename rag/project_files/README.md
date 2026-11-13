# FactoryPulse website

From this directory with your Python environment activated:

```powershell
python -m pip install -r requirements.txt
python server.py
```

Open http://localhost:8000. Keep the terminal running. Ctrl+C stops the server.
The first answer may take longer while the embedding model loads.
Your existing .env must contain GROQ_API_KEY. The key stays on the server.

If the rag environment cannot create a Python process, check access to its original Python installation. Restricted execution environments may deny access even when Python is installed. Install Python 3.11, then create a fresh environment:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

For trusted local-network sharing, use python server.py --host 0.0.0.0 and
visit http://YOUR-PC-LAN-IP:8000. Allow the port on your private network if
Windows Firewall requests it.

A public website needs a Python/container host for this backend, including
PyTorch, the embedding model, and the trusted vectorstore files. Configure
GROQ_API_KEY as a hosting secret, and start with python server.py --host
0.0.0.0 --port PORT_NUMBER behind the host's HTTPS reverse proxy. Add request
rate limits and authentication before exposing the paid model endpoint publicly.
Do not upload .env or the virtual environment. /health checks the web server
only, not model/API readiness. The server serves only the page and named API
routes, so local configuration and knowledge files are not downloadable.

