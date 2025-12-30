# executor.py
import re
import io
import contextlib

def clean_code(code: str) -> str:
    code = re.sub(r"```python", "", code)
    code = re.sub(r"```", "", code)
    return code.strip()

def run_code(code: str) -> str:
    clean = clean_code(code)

    output_buffer = io.StringIO()

    try:
        with contextlib.redirect_stdout(output_buffer):
            exec(clean, {})

        output = output_buffer.getvalue()
        return output if output else "✅ Code executed successfully (no printed output)"

    except Exception as e:
        return f"❌ Error during execution:\n{e}"
