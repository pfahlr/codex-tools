# codex-tools/github/utils.py

import os

def load_token(override=None):
    if override:
        return override
    if "GITHUB_TOKEN" in os.environ:
        return os.environ["GITHUB_TOKEN"]
    token_path = os.path.expanduser("~/.github_token")
    if os.path.exists(token_path):
        with open(token_path) as f:
            return f.read().strip()
    raise RuntimeError("GitHub token not found. Pass via --token or set $GITHUB_TOKEN or ~/.github_token")

def log(msg):
    print(f"[codex-github] {msg}")
