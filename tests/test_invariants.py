"""Keeps the files in invariants/ honest: every reference must point to something real."""
import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).parent.parent
FILES = sorted((ROOT / "invariants").glob("*/*.yaml"))


@pytest.mark.parametrize("file", FILES, ids=lambda file: file.stem)
def test_invariant_file(file):
    invariant = yaml.safe_load(file.read_text())

    assert invariant["id"] == file.stem
    for field in ("rule", "why", "example"):
        assert invariant[field].strip(), f"{field} is empty"

    references = [
        invariant["code"]["kept_by"],
        invariant["code"]["tested_by"],
        invariant["monitoring"]["query"],
        *invariant.get("design", {}).values(),
    ]
    for reference in references:
        path, _, name = reference.partition("::")
        assert (ROOT / path).is_file(), f"{path} does not exist"
        assert re.search(rf"\b{name}\b", (ROOT / path).read_text()), f"{name} is not in {path}"

    listed = (ROOT / "invariants" / "README.md").read_text()
    assert f"({file.parent.name}/{file.name})" in listed, "not listed in invariants/README.md"
