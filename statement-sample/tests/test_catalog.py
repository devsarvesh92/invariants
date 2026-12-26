"""Keeps each domain's invariant catalog and its rule folders in step."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
CATALOGS = sorted(ROOT.glob("*/invariants/README.md"))


@pytest.mark.parametrize("catalog", CATALOGS, ids=lambda path: path.parent.parent.name)
def test_catalog_matches_its_folders(catalog):
    rows = [line for line in catalog.read_text().splitlines() if line.startswith("|")][2:]
    linked = {name for row in rows for name in re.findall(r"\((.+?)/rule\.md\)", row)}
    folders = {path.name for path in catalog.parent.iterdir() if path.is_dir() and path.name != "__pycache__"}
    assert linked == folders

    for row in rows:
        if "**Accepted**" in row:
            assert "/rule.md)" in row, f"accepted, but has no folder: {row}"
    for name in folders:
        folder = catalog.parent / name
        assert (folder / "rule.md").exists(), f"{name} has no rule.md"
        assert (folder / "check.sql").exists(), f"{name} has no production check"
        assert list(folder.glob("test_*.py")), f"{name} has no test"
