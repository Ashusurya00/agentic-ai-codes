# ui.py
import streamlit as st
import base64
from pathlib import Path

def set_bg(image_file: str):
    """
    Sets a full-screen background image and injects
    all UI CSS styles (glass + board).
    """

    img_path = Path(r'C:\Users\aashutosh\OneDrive\Attachments\Desktop\agentic ai\agentic_ml_coder\assests\bg.png')

    if not img_path.exists():
        st.error(f"Background image not found: {img_path}")
        return

    encoded = base64.b64encode(img_path.read_bytes()).decode()

    st.markdown(
        f"""
        <style>
        /* -----------------------------
           Background
        ----------------------------- */
        html, body, [data-testid="stApp"] {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        /* -----------------------------
           Main glass container
        ----------------------------- */
        .glass {{
            background: rgba(15, 15, 15, 0.75);
            border-radius: 18px;
            padding: 32px;
            backdrop-filter: blur(14px);
            box-shadow: 0 12px 45px rgba(0,0,0,0.45);
            color: white;
            max-width: 900px;
            margin: auto;
        }}

        /* -----------------------------
           Code / Output board
        ----------------------------- */
        .board {{
            background: #0e1117;
            border-radius: 14px;
            padding: 16px;
            margin-top: 12px;

            color: #e6edf3;
            font-family: Consolas, "Courier New", monospace;
            font-size: 13px;
            line-height: 1.45;

            box-shadow: inset 0 0 0 1px rgba(255,255,255,0.06);
            max-height: 350px;
            overflow-y: auto;
            white-space: pre-wrap;
        }}

        /* Lock typography inside boards (prevents zooming) */
        .board * {{
            font-size: 13px !important;
            line-height: 1.45 !important;
            font-weight: normal !important;
        }}

        /* -----------------------------
           Buttons
        ----------------------------- */
        div.stButton > button {{
            background: linear-gradient(135deg, #00c6ff, #0072ff);
            color: white;
            border-radius: 10px;
            height: 48px;
            font-size: 16px;
            font-weight: 600;
            border: none;
        }}

        /* -----------------------------
           Text areas
        ----------------------------- */
        textarea {{
            border-radius: 12px !important;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
