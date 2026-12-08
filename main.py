#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes one system-prompt line for AI coding agents, under 200 characters,
that targets a real failure mode: hallucinated library APIs. It names the
behavior precisely (check the call against the installed version's
documentation) and closes the loop the agent would otherwise skip (say so
and stop instead of inventing it).
"""

import os
from pathlib import Path

ENTRY = (
    "Before calling any library function, check it against the installed "
    "version's documentation; if you cannot confirm it exists, say so and "
    "stop instead of inventing it."
)


def build_entry() -> str:
    text = ENTRY
    # Second-pass guard: exactly one sentence — no sentence-ending
    # punctuation may appear anywhere except the final character, so a
    # stray second sentence can never slip into the artifact.
    body = text.rstrip()
    if any(p in body[:-1] for p in (". ", "! ", "? ")):
        raise ValueError("entry must be exactly one sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    if len(text) < 1 or len(text) > 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if len(text.encode("utf-8")) > 200:
        raise ValueError("entry must be at most 200 UTF-8 bytes")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    # Exactly one sentence: no sentence-ending punctuation may appear
    # anywhere except the final character (same guard as build_entry,
    # enforced here too so validate() is complete on its own).
    body = text.strip()
    if any(p in body[:-1] for p in (". ", "! ", "? ")):
        raise ValueError("entry must be exactly one sentence")
    if not text.strip().endswith("."):
        raise ValueError("entry must be one complete sentence")
    if "documentation" not in text:
        raise ValueError("entry must name the verification source (documentation)")
    if "inventing" not in text:
        raise ValueError("entry must name the failure it forbids (inventing)")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
