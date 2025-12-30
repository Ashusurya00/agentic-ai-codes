# agent.py
from google import genai

client = genai.Client(api_key="")

SYSTEM_PROMPT = SYSTEM_PROMPT = """
You are a code generator, NOT an explainer.

STRICT RULES:
- Output ONLY valid Python code
- DO NOT explain anything
- DO NOT add comments outside code
- DO NOT use markdown
- DO NOT use headings or text
- If you violate this, the output is invalid

Write clean, executable Python ML code using:
- pandas
- numpy
- scikit-learn

Print evaluation metrics using print().
"""


def ml_agent_stream(task: str):
    stream = client.models.generate_content_stream(
        model="gemini-2.5-flash",
        contents=f"{SYSTEM_PROMPT}\n\nTask:\n{task}"
    )

    for chunk in stream:
        if chunk.text:
            yield chunk.text
