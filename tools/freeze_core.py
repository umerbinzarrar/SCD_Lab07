"""Record a SHA-256 fingerprint of every core file (run once, at baseline).

Usage:  python tools/freeze_core.py

Writes tests/core_hashes.json. tests/test_open_closed.py then fails if any of
these files is later edited, which turns "I added a channel without touching
existing code" into a claim a machine can check.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE_FILES = [
    "notifications/channel.py",
    "notifications/dispatcher.py",
    "notifications/email_channel.py",
    "notifications/sms_channel.py",
    "notifications/push_channel.py",
]
HASH_FILE = ROOT / "tests" / "core_hashes.json"


def fingerprint(relative_path: str) -> str:
    # Normalise line endings so a Windows/Linux checkout gives the same hash.
    text = (ROOT / relative_path).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(text).hexdigest()


def main() -> None:
    hashes = {path: fingerprint(path) for path in CORE_FILES}
    HASH_FILE.write_text(json.dumps(hashes, indent=2) + "\n", encoding="utf-8")
    for path, digest in hashes.items():
        print(f"{digest[:16]}  {path}")
    print(f"\nBaseline written to {HASH_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
