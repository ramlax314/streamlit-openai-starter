# Streamlit + OpenAI — minimal starter

A tiny Streamlit app that asks a question and sends it to OpenAI using your API key. Works locally and on Streamlit Community Cloud.

## Quickstart

```bash
# 1) Clone and enter
git clone https://github.com/your-username/streamlit-openai-starter.git
cd streamlit-openai-starter

# 2) (Recommended) Create a venv
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# 3) Install deps
pip install -r requirements.txt

# 4) Provide your OpenAI key
# Option A (local env):
export OPENAI_API_KEY=sk-...
# Windows PowerShell: $Env:OPENAI_API_KEY="sk-..."

# Option B (Streamlit secrets):
#   Copy .streamlit/secrets.toml.example to .streamlit/secrets.toml and put your key there.

# 5) Run the app
streamlit run app.py
```

## Deploy (Streamlit Community Cloud)
1. Push this repo to GitHub.
2. In Streamlit Cloud, create a new app pointing to your repo and `app.py`.
3. In **Secrets**, add:
   ```toml
   OPENAI_API_KEY = "sk-..."
   ```
4. Deploy. You can also enter the key in the app sidebar for testing.

## Notes
- Uses the OpenAI **Responses** API via the official Python SDK (`from openai import OpenAI`).
- Streaming is enabled with `client.responses.stream(...)` and `st.write_stream(...)`.
- You can switch models via the sidebar (e.g., `gpt-4o-mini`).
