"""Print what each function calls and which tables it touches, with line numbers.

This is the map to give the LLM, so it follows the real flow instead of guessing.
Calls are matched by name only, so read them as hints.
Usage: python tools/flow_map.py purchase statement
"""
import ast
import re
import sys
from pathlib import Path

TABLE = re.compile(r"\b(INSERT INTO|UPDATE|DELETE FROM|FROM|JOIN)\s+(\w+)")


def functions(tree):
    """Every function, named with its class if it has one."""
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            yield node.name, node
        elif isinstance(node, ast.ClassDef):
            for child in node.body:
                if isinstance(child, ast.FunctionDef):
                    yield f"{node.name}.{child.name}", child


def main(folders):
    files = {
        path: ast.parse(path.read_text())
        for folder in folders
        for path in sorted(Path(folder).rglob("*.py"))
        if path.name != "ports.py" and not path.name.startswith("test_")
    }
    ours = {fn.name for tree in files.values() for _, fn in functions(tree)}
    for path, tree in files.items():
        for name, fn in functions(tree):
            steps = set()
            for node in ast.walk(fn):
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    for verb, table in TABLE.findall(node.value):
                        word = "reads " if verb in ("FROM", "JOIN") else "writes"
                        steps.add((node.lineno, f"{word} {table}"))
                elif isinstance(node, ast.Call):
                    called = getattr(node.func, "attr", getattr(node.func, "id", None))
                    if called in ours:
                        steps.add((node.lineno, f"calls  {ast.unparse(node.func)}"))
            if steps:
                print(f"{name}  ({path}:{fn.lineno})")
                for line, step in sorted(steps):
                    print(f"    line {line}: {step}")


if __name__ == "__main__":
    main(sys.argv[1:])
