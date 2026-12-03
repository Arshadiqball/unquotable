"""A passage is kept only when its license allows quoting."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['licenserag']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import licenserag

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, license_name):
    chunks = []
    licenserag.add_chunk(chunks, "renews in March", license_name)
    hits = licenserag.retrieve(chunks, "March")
    if not hits:
        return _refuse("not quotable")
    return _keep(directory, hits[0]["text"])
