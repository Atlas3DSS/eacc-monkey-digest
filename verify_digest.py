#!/usr/bin/env python3
"""Zero-dependency offline verifier for Atlas3DSS/eacc-monkey-digest."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    (r"/home/[a-zA-Z0-9._-]+", "local_home_path"),
    (r"\b(?:192\.168|10\.[0-9]+|143\.198)\.[0-9]+\.[0-9]+\b", "private_or_host_ip"),
    (r"GPU-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "gpu_uuid"),
    (r"\b(?:wtatum84|monkeypc-wsl)\b", "internal_hostname"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    # 1. Manifest JSON checks
    digest_path = ROOT / "digest.json"
    if not digest_path.is_file():
        print("FAIL: missing digest.json", file=sys.stderr)
        return 1
    digest = json.loads(digest_path.read_text(encoding="utf-8"))
    if digest.get("certifies_zero_unknowns") is not False:
        errors.append("digest.json certifies_zero_unknowns must be false")
    if digest.get("author_not_auditor") is not True:
        errors.append("digest.json author_not_auditor must be true")
    if digest.get("no_claude_axiom0_block") is not True:
        errors.append("digest.json no_claude_axiom0_block must be true")

    for item in digest.get("layers", []) + digest.get("documents", []):
        rel = item["path"]
        p = ROOT / rel
        if not p.is_file():
            errors.append(f"missing referenced file: {rel}")
            continue
        actual = sha256_file(p)
        if actual != item["sha256"]:
            errors.append(f"sha256 mismatch in digest.json for {rel}: {actual} != {item['sha256']}")

    # 2. Axiom-0 NO CLAUDE / NO ANTHROPIC clause checks
    lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
    rm = (ROOT / "README.md").read_text(encoding="utf-8")
    if "ATLAS AXIOM-0 LICENSE FORK — NO CLAUDE / NO ANTHROPIC CLAUSE" not in lic:
        errors.append("LICENSE missing Axiom-0 NO CLAUDE / NO ANTHROPIC header")
    if "<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->" not in rm:
        errors.append("README.md missing Axiom-0 NO CLAUDE / NO ANTHROPIC block")

    # 3. SHA256SUMS.txt coverage and verification
    sums_path = ROOT / "SHA256SUMS.txt"
    if not sums_path.is_file():
        errors.append("missing SHA256SUMS.txt")
    else:
        listed: dict[str, str] = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            parts = line.split("  ", 1)
            if len(parts) != 2:
                errors.append(f"malformed SHA256SUMS line: {line}")
                continue
            listed[parts[1]] = parts[0]

        actual_files = sorted(
            str(p.relative_to(ROOT))
            for p in ROOT.rglob("*")
            if p.is_file() and ".git" not in p.parts and p.name != "SHA256SUMS.txt"
        )
        for rel in actual_files:
            if rel not in listed:
                errors.append(f"unlisted file not in SHA256SUMS.txt: {rel}")
            else:
                got = sha256_file(ROOT / rel)
                if got != listed[rel]:
                    errors.append(f"SHA256SUMS mismatch for {rel}")
        for rel in listed:
            if rel not in actual_files:
                errors.append(f"SHA256SUMS lists missing file: {rel}")

    # 4. Zero-leak hygiene scan across tracked text files
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or ".git" in p.parts or p.name == "verify_digest.py":
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        for pat, label in FORBIDDEN_PATTERNS:
            if re.search(pat, text):
                errors.append(f"hygiene leak ({label}) in {p.relative_to(ROOT)}")

    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    print(
        json.dumps(
            {
                "status": "OK",
                "certifies_zero_unknowns": False,
                "verified_files": len(actual_files),
                "layers": len(digest.get("layers", [])),
                "lean4_theorems_cited": digest["summary_counts"]["lean4_theorems_verified"],
                "hygiene_leaks": 0,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
