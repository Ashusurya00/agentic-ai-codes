# app.py
import streamlit as st
from agent import ml_agent_stream
from executor import run_code
from ui import set_bg

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(
    page_title="Smol ML Coder Agent",
    layout="centered"
)

# -----------------------------
# Background
# -----------------------------
set_bg("assets/bg.jpg")

# -----------------------------
# Helper: sanitize streamed text
# -----------------------------
def sanitize_stream(text: str) -> str:
    """
    Removes unwanted explanation-like text that Gemini
    may leak during streaming.
    """
    banned_starts = [
        "Here is", "Here’s", "Sure", "Below is",
        "Explanation", "This code", "The following"
    ]

    stripped = text.strip()
    for b in banned_starts:
        if stripped.startswith(b):
            return ""

    return text


# -----------------------------
# UI START
# -----------------------------
st.markdown("<div class='glass'>", unsafe_allow_html=True)

st.markdown("""
# 🤖 Smol ML Coder Agent  
### Gemini-powered Agentic ML Assistant (Streaming)

Describe your ML task and watch the code generate **live**.
""")

task = st.text_area(
    "🧠 Your ML Task",
    height=150,
    placeholder="e.g. Create a synthetic dataset, train a RandomForest, and print accuracy"
)

# -----------------------------
# Main action
# -----------------------------
if st.button("🚀 Generate & Run"):
    if not task.strip():
        st.warning("Please enter an ML task.")
    else:
        # ---- Code generation (streaming) ----
        st.markdown("### 🧩 Generated Code")

        code_placeholder = st.empty()
        generated_code = ""

        with st.spinner("🧠 Agent generating code..."):
            for token in ml_agent_stream(task):
                token = sanitize_stream(token)
                generated_code += token

                code_placeholder.markdown(
                    f"<div class='board'>{generated_code}</div>",
                    unsafe_allow_html=True
                )

        # ---- Execution ----
        st.markdown("### 📊 Execution Output")

        with st.spinner("⚙️ Executing code safely..."):
            result = run_code(generated_code)

        st.markdown(
            f"<div class='board'>{result}</div>",
            unsafe_allow_html=True
        )

# -----------------------------
# UI END
# -----------------------------
st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    "<p style='text-align:center; color:white; margin-top:20px;'>"
    "Built by Ashutosh • Agentic AI + Gemini"
    "</p>",
    unsafe_allow_html=True
)
