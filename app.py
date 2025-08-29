import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Ask a Question — OpenAI", page_icon="💬", layout="centered")
st.title("💬 Ask your question")

# --- API key handling ---
def get_api_key():
    # 1) Sidebar input takes priority (masked)
    key_from_sidebar = st.sidebar.text_input("OpenAI API Key", type="password", help="Get one from platform.openai.com → API keys")
    if key_from_sidebar:
        return key_from_sidebar.strip()

    # 2) Streamlit secrets (recommended for deploys)
    if "OPENAI_API_KEY" in st.secrets:
        return st.secrets["OPENAI_API_KEY"]

    # 3) Environment variable fallback
    return os.getenv("OPENAI_API_KEY", "").strip()

api_key = get_api_key()
if not api_key:
    st.info("Add your OpenAI API key in the sidebar, or set OPENAI_API_KEY in Streamlit secrets or your environment.")

# --- Model selection ---
DEFAULT_MODEL = "gpt-4o-mini"  # safe, fast default; change if you prefer another available model
model = st.sidebar.text_input("Model", value=DEFAULT_MODEL, help="Any available text model, e.g., gpt-4o-mini. See OpenAI Models docs for the latest.")

# --- Prompt input ---
prompt = st.text_area("Your question", placeholder="Ask anything...", height=120)
col1, col2 = st.columns([1,1])
with col1:
    do_stream = st.toggle("Stream output", value=True)
with col2:
    submitted = st.button("Ask", use_container_width=True)

# --- Ask OpenAI ---
if submitted:
    if not prompt.strip():
        st.warning("Please enter a question first.")
        st.stop()
    if not api_key:
        st.error("No API key found. Provide it in the sidebar or via secrets/environment.")
        st.stop()

    client = OpenAI(api_key=api_key)

    st.subheader("Response")

    if do_stream:
        # Stream with OpenAI Responses API and Streamlit's write_stream
        def text_streamer():
            with client.responses.stream(
                model=model,
                input=prompt,
            ) as stream:
                for event in stream:
                    # Stream just the text deltas as they arrive
                    if event.type == "response.output_text.delta":
                        yield event.delta
                    elif event.type == "response.completed":
                        break
        st.write_stream(text_streamer())
    else:
        resp = client.responses.create(
            model=model,
            input=prompt,
        )
        st.write(resp.output_text)

# --- Footer ---
st.markdown("""
<div style='opacity:.7; font-size:0.9em;'>
Tip: Save your key in <code>.streamlit/secrets.toml</code> as <code>OPENAI_API_KEY</code> for easier deploys.
</div>
""", unsafe_allow_html=True)
