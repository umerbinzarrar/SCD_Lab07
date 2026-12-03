"""Mechanical proof of the Open/Closed claim.

These tests FAIL if any existing core file is modified after the baseline.
Adding a new channel (a new file) is allowed; editing an old one is not.

Two independent checks:
  1. SHA-256 fingerprints stored in tests/core_hashes.json (works without git).
  2. git: since the baseline tag, notifications/ may only gain new files
     (status "A"), never have files modified ("M") or deleted ("D").
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from freeze_core import CORE_FILES, HASH_FILE, fingerprint  # noqa: E402

BASELINE_TAG = "baseline-core"


@pytest.mark.parametrize("core_file", CORE_FILES)
def test_core_file_is_unchanged_since_baseline(core_file):
    baseline = json.loads(HASH_FILE.read_text(encoding="utf-8"))
    assert fingerprint(core_file) == baseline[core_file], (
        f"{core_file} was edited. Extend the system with a NEW channel class "
        f"instead of modifying existing code."
    )


def _git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


@pytest.mark.skipif(shutil.which("git") is None, reason="git not installed")
def test_git_shows_only_added_files_in_core_package():
    if _git("rev-parse", "--verify", BASELINE_TAG).returncode != 0:
        pytest.skip(f"no '{BASELINE_TAG}' tag in this checkout")

    committed = _git("diff", "--name-status", BASELINE_TAG, "HEAD", "--", "notifications/")
    uncommitted = _git("diff", "--name-status", "HEAD", "--", "notifications/")
    changes = [
        line.split("\t")
        for line in (committed.stdout + uncommitted.stdout).splitlines()
        if line.strip()
    ]
    touched = [path for status, *paths in changes if status != "A" for path in paths]
    assert not touched, f"existing core files were changed: {touched}"
