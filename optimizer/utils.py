import re
import difflib
import textwrap

def extract_code_blocks(text):
    """Return the first Python code block from the model output."""
    match = re.search(r"```(?:python)?\n(.*?)```", text, re.S)
    if match:
        return match.group(1).strip()
    return text.strip()

def format_with_black(code_str, line_length=88):
    """
    Format code using Black. If Black fails, return the original.
    """
    try:
        import black
        mode = black.Mode(line_length=line_length)
        return black.format_str(code_str, mode=mode)
    except Exception:
        return textwrap.dedent(code_str).strip()

def unified_diff(a, b, fromfile="original.py", tofile="optimized.py"):
    """Generate a unified diff string between original and optimized code."""
    a_lines = a.splitlines(keepends=True)
    b_lines = b.splitlines(keepends=True)
    diff = difflib.unified_diff(a_lines, b_lines, fromfile=fromfile, tofile=tofile)
    return "".join(diff)