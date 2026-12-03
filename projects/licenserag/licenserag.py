"""licenserag — do not quote a chunk whose license forbids it."""
from __future__ import annotations

QUOTABLE = {"mit", "cc-by", "public-domain"}


def add_chunk(chunks: list[dict], text: str, license_name: str) -> dict:
    if not text.strip() or not license_name.strip():
        raise ValueError("text and license required")
    row = {"text": text.strip(), "license": license_name.strip().lower()}
    chunks.append(row)
    return row


def retrieve(chunks: list[dict], term: str) -> list[dict]:
    if not term.strip():
        raise ValueError("term required")
    needle = term.lower()
    hits = []
    for chunk in chunks:
        if needle in chunk["text"].lower() and chunk["license"] in QUOTABLE:
            hits.append({"text": chunk["text"], "license": chunk["license"]})
    return hits
