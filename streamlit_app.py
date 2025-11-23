# streamlit_app.py
import streamlit as st
from optimizer.client import optimize_code
from optimizer.prompts import OPTIMIZE_PROMPT
from optimizer.utils import extract_code_blocks, format_with_black, unified_diff
import tiktoken

st.set_page_config(page_title="CodeMate AI — Code Optimizer", layout="wide")

st.title("🧠 CodeMate AI — Code Optimizer")
st.markdown("Paste your Python function below and click **Optimize** to get improved code and explanations.")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Input — Original Code")
    default_code = """def sum_of_squares(arr):
    s = 0
    for i in range(len(arr)):
        s += arr[i] * arr[i]
    return s
"""
    user_code = st.text_area("Paste Python code here:", value=default_code, height=240)
    max_tokens = st.slider("Max tokens", 200, 1500, 800)
    temperature = st.slider("Temperature (creativity)", 0.0, 1.0, 0.0, 0.1)
    optimize_btn = st.button("🚀 Optimize Code")

with col2:
    st.subheader("Output — Optimized Code")
    optimized_code_box = st.empty()
    explanation_box = st.empty()
    diff_box = st.empty()
    raw_response_box = st.expander("🔍 Raw Model Response (debug)")

if optimize_btn:
    with st.spinner("CodeMate AI is optimizing your code..."):
        user_payload = OPTIMIZE_PROMPT + "\n\nINPUT CODE:\n```python\n" + user_code + "\n```"
        messages = [
            {"role": "system", "content": "You are a helpful assistant that optimizes Python code."},
            {"role": "user", "content": user_payload},
        ]
        resp = optimize_code(messages, max_tokens=max_tokens, temperature=temperature)
        # Handle both Groq object and fallback dict
        try:
            # Groq object style
            model_text = resp.choices[0].message.content
        except AttributeError:
            # Fallback dict style (our mock response)
            model_text = resp["choices"][0]["message"]["content"]

        raw_response_box.write(resp)

        optimized_code = extract_code_blocks(model_text)
        formatted_optimized = format_with_black(optimized_code)
        formatted_original = format_with_black(user_code)

        optimized_code_box.code(formatted_optimized, language="python")

        # Explanation
        if "EXPLANATION" in model_text:
            explanation = model_text.split("EXPLANATION:", 1)[-1].strip()
            explanation_box.markdown("### 📝 Explanation")
            explanation_box.write(explanation)
        else:
            explanation_box.write("No explanation found in model output.")

        # Diff
        diff_text = unified_diff(formatted_original, formatted_optimized)
        if diff_text.strip():
            diff_box.subheader("🧩 Diff (Original → Optimized)")
            diff_box.text(diff_text)
        else:
            diff_box.info("No visible changes detected.")

        # Token usage
        try:
            enc = tiktoken.encoding_for_model(resp["model"])
            prompt_tokens = sum(len(enc.encode(m["content"])) for m in messages)
            completion_tokens = resp.usage.total_tokens
            total_tokens = resp.usage.total_tokens
            st.caption(f"Tokens used — Prompt: {prompt_tokens} | Completion: {completion_tokens} | Total: {total_tokens}")
        except Exception:
            pass
