"""Print what each function calls and which tables it touches, with line numbers.

This is the map to give the LLM, so it follows the real flow instead of guessing.
Usage: python tools/flow_map.py billing
"""
import ast
import re
import sys
from pathlib import Path

TABLE = re.compile(r"\b(INSERT INTO|UPDATE|DELETE FROM|FROM|JOIN)\s+(\w+)")


def main(folder):
    files = {p: ast.parse(p.read_text()) for p in sorted(Path(folder).rglob("*.py"))}
    ours = {n.name for t in files.values() for n in ast.walk(t) if isinstance(n, ast.FunctionDef)}
    for path, tree in files.items():
        for fn in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
            print(f"{fn.name}  ({path}:{fn.lineno})")
            steps = []
            for node in ast.walk(fn):
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    for verb, table in TABLE.findall(node.value):
                        word = "reads " if verb in ("FROM", "JOIN") else "writes"
                        steps.append((node.lineno, f"{word} {table}"))
                elif isinstance(node, ast.Call) and getattr(node.func, "id", None) in ours:
                    steps.append((node.lineno, f"calls  {node.func.id}"))
            for line, step in sorted(steps):
                print(f"    line {line}: {step}")


if __name__ == "__main__":
    main(sys.argv[1])
