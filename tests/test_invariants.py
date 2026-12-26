"""Keeps the files in invariants/ honest: every reference must point to something real."""
import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).parent.parent


def read_rules():
    for file in sorted((ROOT / "invariants").glob("*.md")):
        if file.name != "README.md":
            for rule in file.read_text().split("\n## ")[1:]:
                yield pytest.param(rule, id=f"{file.stem}: {rule.splitlines()[0]}")


@pytest.mark.parametrize("rule", list(read_rules()))
def test_rule_is_complete_and_its_references_are_real(rule):
    for part in ("**Why it matters:**", "**Example:**", "**Must not:**", "```yaml"):
        assert part in rule

    block = yaml.safe_load(re.search(r"```yaml\n(.*?)```", rule, re.DOTALL)[1])
    assert Path(block["monitoring"]["query"]).stem == block["id"]

    references = [
        *block["applies_to"],
        block["code"]["kept_by"],
        block["code"]["tested_by"],
        block["monitoring"]["query"],
        *block.get("design", {}).values(),
    ]
    for reference in references:
        path, _, name = reference.partition("::")
        assert (ROOT / path).is_file(), f"{path} does not exist"
        assert re.search(rf"\b{name}\b", (ROOT / path).read_text()), f"{name} is not in {path}"


def test_every_domain_is_listed():
    listed = (ROOT / "invariants" / "README.md").read_text()
    for file in (ROOT / "invariants").glob("*.md"):
        assert file.name == "README.md" or f"({file.name})" in listed
