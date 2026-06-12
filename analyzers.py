# Extended analyzers for code review
import re

def check_function_length(code, threshold=50):
    """Find functions that exceed line threshold."""
    long_funcs = []
    for m in re.finditer(r"def (\w+)\([^)]*\):", code):
        start = code[:m.start()].count("\n") + 1
        # Count lines until next def or class
        rest = code[m.end():]
        end_marker = re.search(r"(\ndef |\nclass |\Z)", rest)
        func_lines = rest[:end_marker.start() if end_marker else len(rest)].count("\n")
        if func_lines > threshold:
            long_funcs.append({"name": m.group(1), "start": start, "lines": func_lines})
    return long_funcs

def check_import_usage(code):
    """Find unused imports."""
    imports = re.findall(r"import (\w+)", code)
    unused = []
    for imp in imports:
        if imp not in code.split("import")[0] and code.count(imp) <= 1:
            unused.append(imp)
    return unused
