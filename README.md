# Lab 07 – Pluggable Notification Channels (Campus Event System)

Multi-channel notifications (email, SMS, push, and later WhatsApp). New channels
can be added without editing code that already works.

## Design
- `notifications/channel.py`: the `NotificationChannel` interface (one method, `send()`)
- `notifications/email_channel.py`, `sms_channel.py`, `push_channel.py`: concrete channels
- `notifications/dispatcher.py`: `NotificationDispatcher` sends one notification to **every** channel in its list. It has no knowledge of any concrete channel.
- `main.py`: the composition root, the only place that chooses which channels are active
- `notifications/whatsapp_channel.py`: the extension, added after the baseline as a **new file**

Pattern: Strategy-style pluggable channels, used as a broadcast list (Observer-like fan-out).
The lab report explains why this was chosen over a full Observer/event bus.

## Run
```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
.venv\Scripts\python -m pytest
```

## Proof of extensibility (mechanically checked)
`tests/test_open_closed.py` **fails if any existing core file is edited**:
1. It compares SHA-256 fingerprints of the five core files with `tests/core_hashes.json` (recorded at baseline by `tools/freeze_core.py`).
2. It runs `git diff --name-status baseline-core` and requires `notifications/` to contain **only added (A)** files.

Evidence in `evidence/`:
- `git_diff_proof.txt`: since the `baseline-core` tag, the only change in `notifications/` is `A notifications/whatsapp_channel.py`. The only edited file is the composition root `main.py` (two added lines that wire the new channel in).
- `pytest_output.txt`: all 13 tests pass after the extension.
- `tamper_test_fails.txt`: a one-line edit to `dispatcher.py` makes the guard tests fail. The edit was then reverted.
- `demo_output.txt`: demo run with four channels.
