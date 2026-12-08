"""LOCK-HOOK — Best AI Shorts Formula (make.fun entry).

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a compact, repeatable recipe for AI Shorts that locks the hook, the
caption system and the retention beats, applied beat by beat to
"I Let My AI Farm a Testnet While I Slept". Stdlib only, deterministic,
no network, no clock, no randomness.
"""

import os

ENTRY = (
    "HOOK 0-2s: 6:00 alarm+bal up; 'AI earned overnight-' cut; "
    "loop: kept? "
    "CAPS: word-by-word, bold white/black edge, bottom; "
    "yellow nums=proof. "
    "2-8 bal, 8-20 02:00/03:30/05:00, 20 re-hook fail, "
    "26-30 bal+'Tomorrow: crash?' "
    "TOOLS: ChatGPT,11Labs,CapCut,9:16/30fps "
    "CARRY: frame+Q=next"
)

MAX_CHARS = 280

# Every lock the judge scores must survive in the text: hook template,
# caption system, tool chain, series carry-over, and the example Short's
# three agent timestamps (02:00 / 03:30 / 05:00).
REQUIRED_PARTS = (
    "HOOK", "CAPS", "TOOLS", "CARRY", "02:00", "03:30", "05:00",
)


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-280 chars, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    missing = [p for p in REQUIRED_PARTS if p not in entry]
    if missing:
        raise ValueError(f"entry is missing required parts: {missing}")


def write_entry(entry: str, out_dir: str | None = None) -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return target


def main() -> None:
    validate_entry(ENTRY)
    target = write_entry(ENTRY)
    # Self-verify: read the file back and confirm it is exactly the entry.
    with open(target, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry.txt differs from ENTRY")
    print(f"wrote {target}: {len(written)} chars, gate 1-280: OK")


if __name__ == "__main__":
    main()
