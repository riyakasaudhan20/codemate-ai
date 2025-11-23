# CodeMate AI — Code Optimizer

A small Streamlit app that sends Python code to an optimizer service (LLM) and shows an improved version, explanation and a diff. Designed for iterative local use and demos.

## Features
- Paste a Python function and get an optimized version.
- View formatted optimized code (Black).
- See a unified diff between original and optimized code.
- View model explanation and raw model response for debugging.
- Token usage summary (when returned by the model client).

## Repo structure
- streamlit_app.py — Streamlit front-end.
- optimizer/ — core integration and helpers:
  - client.py — model client wrapper (optimize_code).
  - prompts.py — prompt templates (OPTIMIZE_PROMPT).
  - utils.py — helpers: extract_code_blocks, format_with_black, unified_diff.
  - core.py — (optional internal logic).
- requirements.txt — (recommended) Python dependencies.

## Quickstart (Windows PowerShell)

1. Clone or open the repo in VS Code and open an integrated terminal.

2. Create & activate a virtual environment (recommended):
```powershell
# Create
python -m venv .venv

# Activate (PowerShell)
& .\.venv\Scripts\Activate.ps1
```

3. Install dependencies:
```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```
If you don't have a requirements.txt yet, at minimum install:
```powershell
python -m pip install streamlit tiktoken black
```

4. Configure credentials
- Do NOT hardcode API keys.
- Export an environment variable (example; adapt to your client implementation):
```powershell
$env:OPENAI_API_KEY = "sk-..."  # replace with your key
```
Or use a .env file and load it in your client code. Make sure .env is in .gitignore.

5. Run the app (use venv python to avoid broken launchers):
```powershell
python -m streamlit run streamlit_app.py
```

## Recommended .gitignore
Ignore virtual environments, secrets and editor folders. Example:
```gitignore
# Python
__pycache__/
*.py[cod]

# Venvs
.venv/
.code/
venv/

# Env files
.env
.env.*

# Editor
.vscode/
```

## Troubleshooting

- Fatal error in launcher: Unable to create process ... streamlit.exe
  - Cause: streamlit wrapper executable points to a removed/moved Python path.
  - Fixes:
    - Run with the venv Python: `python -m streamlit run streamlit_app.py`
    - Reinstall Streamlit inside the activated venv:
      `python -m pip install --upgrade --force-reinstall streamlit`
    - Inspect which executable is being used:
      ```powershell
      where streamlit
      Get-Command streamlit
      ```
    - If problems persist, recreate the venv:
      ```powershell
      Remove-Item -Recurse .venv
      python -m venv .venv
      & .\.venv\Scripts\Activate.ps1
      python -m pip install -r requirements.txt
      ```


## Example usage
1. Start app.
2. Paste a Python function into the left pane.
3. Click "🚀 Optimize Code".
4. Review optimized code, explanation and diff in the right pane.

---