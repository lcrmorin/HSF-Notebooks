"""Reuse a paired notebook's named definitions without running its examples.

This is a teaching convenience for this repository, not a package API. Only
explicitly marked function/class definitions are loaded. They share the caller's
namespace, just as when the definitions lived in the use-case notebook.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path

IMPLEMENTATIONS = Path(__file__).resolve().parent / "implementations"


def load_implementation(lesson: str, block: str, namespace: dict) -> None:
    """Define one block at its original place in the use-case execution order.

    Defaults are evaluated now; function bodies see subsequent scenario changes.
    No imports, data reads, plots, or other example cells are executed implicitly.
    Reading on each call makes edits visible without restarting the kernel.
    """
    if not lesson or Path(lesson).name != lesson or "/" in lesson or "\\" in lesson:
        raise ValueError("lesson must be a notebook stem, without a path")
    path = IMPLEMENTATIONS / f"{lesson}.ipynb"
    notebook = json.loads(path.read_text(encoding="utf-8"))
    blocks = {}
    for cell in notebook["cells"]:
        name = cell.get("metadata", {}).get("hsf_definition_block")
        if name is None:
            continue
        if name in blocks:
            raise ValueError(f"Duplicate definition block: {name}")
        if cell["cell_type"] != "code":
            raise ValueError(f"Definition block is not code: {name}")
        source = cell["source"]
        blocks[name] = "".join(source) if isinstance(source, list) else source
    if block not in blocks:
        raise KeyError(f"No definition block {block!r} in {path.name}")
    source = blocks[block]
    tree = ast.parse(source, filename=f"{path}#{block}")
    if not tree.body or any(
        not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        for node in tree.body
    ):
        raise ValueError(f"Block {block!r} must contain only definitions")
    exec(compile(tree, f"{path}#{block}", "exec"), namespace)
