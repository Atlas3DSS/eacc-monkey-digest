#!/usr/bin/env python3
"""Zero-dependency offline verifier for Atlas3DSS/eacc-monkey-digest.

Validates manifest invariants in ``digest.json``, SHA-256 checksums across
``digest.json`` and ``SHA256SUMS.txt``, Axiom-0 license notices in ``LICENSE``
and ``README.md``, and zero-leak hygiene across all tracked files.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    (r"/home/[a-zA-Z0-9._-]+", "local_home_path"),
    (
        r"\b(?:192\.168|10\.[0-9]+|143\.198)\.[0-9]+\.[0-9]+\b",
        "private_or_host_ip",
    ),
    (
        r"GPU-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
        "gpu_uuid",
    ),
    (r"\b(?:wtatum84|monkeypc-wsl)\b", "internal_hostname"),
]

AXIOM0_LICENSE_HEADER = (
    "ATLAS AXIOM-0 LICENSE FORK — NO CLAUDE / NO ANTHROPIC CLAUSE"
)
AXIOM0_README_MARKER = "<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->"


def sha256_file(path: Path) -> str:
    """Compute the lowercase hexadecimal SHA-256 digest of a file.

    Args:
        path: Filesystem path to the file to hash.

    Returns:
        64-character lowercase hexadecimal SHA-256 digest string.

    Raises:
        OSError: If ``path`` cannot be opened or read.
    """
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    """Run all offline manifest, checksum, license, and hygiene checks.

    Reads ``digest.json``, ``LICENSE``, ``README.md``, ``SHA256SUMS.txt``,
    and all non-``.git`` files under ``ROOT``. Prints a JSON summary to
    stdout on success, or diagnostic ``FAIL:`` lines to stderr on failure.

    Returns:
        ``0`` if every verification check passes; ``1`` otherwise.

    Raises:
        OSError: If required repository files cannot be read.
        json.JSONDecodeError: If ``digest.json`` is not valid JSON.
    """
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
        target = ROOT / rel
        if not target.is_file():
            errors.append(f"missing referenced file: {rel}")
            continue
        actual = sha256_file(target)
        if actual != item["sha256"]:
            errors.append(
                f"sha256 mismatch in digest.json for {rel}: "
                f"{actual} != {item['sha256']}"
            )

    # 2. Axiom-0 NO CLAUDE / NO ANTHROPIC clause checks
    lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if AXIOM0_LICENSE_HEADER not in lic:
        errors.append(
            "LICENSE missing Axiom-0 NO CLAUDE / NO ANTHROPIC header"
        )
    if AXIOM0_README_MARKER not in readme:
        errors.append(
            "README.md missing Axiom-0 NO CLAUDE / NO ANTHROPIC block"
        )

    # 3. SHA256SUMS.txt coverage and verification
    sums_path = ROOT / "SHA256SUMS.txt"
    actual_files: list[str] = []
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
            if (
                p.is_file()
                and ".git" not in p.parts
                and p.name != "SHA256SUMS.txt"
            )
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
    for path in sorted(ROOT.rglob("*")):
        if (
            not path.is_file()
            or ".git" in path.parts
            or path.name == "verify_digest.py"
        ):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for pat, label in FORBIDDEN_PATTERNS:
            if re.search(pat, text):
                rel_path = path.relative_to(ROOT)
                errors.append(f"hygiene leak ({label}) in {rel_path}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    lean4_count = digest["summary_counts"]["lean4_theorems_verified"]
    print(
        json.dumps(
            {
                "status": "OK",
                "certifies_zero_unknowns": False,
                "verified_files": len(actual_files),
                "layers": len(digest.get("layers", [])),
                "lean4_theorems_cited": lean4_count,
                "hygiene_leaks": 0,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
