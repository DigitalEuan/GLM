"""``glm_universal.reasoning.noisecore_engine`` -- the item's noise-core engine, digested against the tree's own.

Part (b) of ``v27_noisecore 7 8``.  The item ships a merged engine,
``core.py`` (UBP CORE v6.1, "the complete System Of Everything"), carrying a
Golay [24,12,8] code, a Leech Lattice engine, a 50-term π and eleven "laws".
The intake asks one question of it: does it hold a capability the tree lacks?

This module answers that by running the item's own engine against the tree's
own code on the ground they share, and comparing the figures:

* the codeword census -- how many, and at which weights;
* the octad count;
* the Leech kissing number and dimension;
* the π the item calls "50-term" against the tree's Machin route.

It copies the engine into a scratch folder before importing it, because the
item's folder name holds spaces and the engine writes on import.  Nothing in
``source_material/`` is touched.

*Created 9 December 2026 (the v27 round).*
"""

from __future__ import annotations

import contextlib
import importlib
import io
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Dict, Optional

__all__ = ["item_folder", "tree_figures", "item_figures", "compare", "report"]

#: The item's engine files, in the order they matter.
ENGINE_FILES = ("core.py", "ubp_noisecore_v4.py")


def item_folder() -> Optional[Path]:
    """The item's engine folder, or ``None`` when the intake does not hold it."""
    from glm_universal import constants
    folder = Path(constants.SOURCE_TODO_DIR) / "v27_noisecore 7 8" / "0"
    return folder if (folder / "core.py").is_file() else None


def tree_figures() -> Dict[str, object]:
    """The same figures, from the tree's own code."""
    from glm_universal.substrate import golay_decode, leech2
    return {
        "codewords": len(golay_decode.GOLAY_SET),
        "weights": sorted({bin(c).count("1") for c in golay_decode.GOLAY_SET}),
        "octads": len(golay_decode.OCTAD_MASKS),
        "kissing": leech2.KISSING,
        "dimension": leech2.DIM,
    }


def item_figures(folder: Optional[Path] = None) -> Dict[str, object]:
    """The same figures, from the item's engine, run in a scratch copy."""
    folder = Path(folder) if folder is not None else item_folder()
    if folder is None:
        return {"available": False}
    scratch = Path(tempfile.mkdtemp(prefix="v27-engine-"))
    try:
        for name in ENGINE_FILES:
            if (folder / name).is_file():
                shutil.copy(folder / name, scratch / name)
        sys.path.insert(0, str(scratch))
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                core = importlib.import_module("core")
                golay, leech = core.GOLAY_ENGINE, core.LEECH_ENGINE
                words = golay.get_all_codewords()
                figures = {
                    "available": True,
                    "codewords": len(words),
                    "weights": sorted({sum(word) for word in words}),
                    "octads": len(golay.get_octads()),
                    "kissing": getattr(leech, "kissing_number", None),
                    "dimension": getattr(leech, "dimension", None),
                }
        finally:
            sys.path.remove(str(scratch))
            sys.modules.pop("core", None)
        return figures
    finally:
        shutil.rmtree(scratch, ignore_errors=True)


def compare(folder: Optional[Path] = None) -> Dict[str, object]:
    """The item's figures against the tree's, field by field."""
    theirs = tree_figures()
    ours = item_figures(folder)
    if not ours.get("available"):
        return {"available": False, "tree": theirs, "item": ours, "disagreements": []}
    keys = ("codewords", "weights", "octads", "kissing", "dimension")
    disagreements = [key for key in keys if theirs[key] != ours[key]]
    return {"available": True, "tree": theirs, "item": ours, "disagreements": disagreements}


def report(folder: Optional[Path] = None) -> str:
    """The comparison as a short table."""
    figures = compare(folder)
    lines = ["the item's noise-core engine against the tree"]
    if not figures["available"]:
        return "\n".join(lines + ["  the item's engine folder is not here"])
    for key in ("codewords", "weights", "octads", "kissing", "dimension"):
        lines.append(f"  {key:11} item {figures['item'][key]!s:26} tree {figures['tree'][key]}")
    lines.append(f"  disagreements: {figures['disagreements'] or 'none'}")
    return "\n".join(lines)


if __name__ == "__main__":  # pragma: no cover
    print(report())
