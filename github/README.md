# codex-github

**codex-github** is a GitHub CLI bridge designed to integrate seamlessly with Codex workflows. It automates issue creation from code reviews, enables task resolution via Codex, and manages issue lifecycles — all from the command line.

---

## 📦 Directory Structure

```
codex-tools/
├── github/
│   ├── __main__.py           # CLI entrypoint
│   ├── github_client.py      # GitHub API interface
│   ├── issue_manager.py      # Issue handling logic
│   ├── review_parser.py      # Parses review comments into issues
│   └── utils.py              # Shared helpers
```

---

## 🚀 Getting Started

### 🔧 Requirements
- Python 3.8+
- GitHub Personal Access Token
- Codex CLI installed and on PATH (`codex`)
- Install Python dependencies:

```bash
pip install PyGithub
```

---

## 🧪 Usage

Navigate to the `codex-tools/` root and use the CLI:

```bash
python -m github [COMMAND] [OPTIONS]
```

You can alias it for convenience:
```bash
alias codex-github='python -m github'
```

---

## 🧰 Commands

### 1. Convert Review Comments into Issues
```bash
codex-github reviews-to-issues --repo <owner>/<repo> [--token <token>]
```
🔍 Scans open PRs for review comments with keywords (e.g., "bug", "fix", etc.), and turns them into GitHub issues.

### 2. List Open Issues
```bash
codex-github list-issues --repo <owner>/<repo> [--label <label>]
```
📋 Displays open issues. Optionally filter by label (e.g., `codex-auto`).

### 3. Resolve Issue with Codex
```bash
codex-github resolve-issue --repo <owner>/<repo> --issue <number>
```
🤖 Feeds the issue body to Codex as a prompt for resolution.

### 4. Close Issue with Commit Reference
```bash
codex-github close-issue --repo <owner>/<repo> --issue <number> --commit <hash>
```
✅ Posts a comment and closes the issue, linking the commit used to resolve it.

---

## 🔐 Authentication

You can supply your GitHub token in one of three ways:
- `--token <your_token>` on the command line
- `GITHUB_TOKEN` environment variable
- `~/.github_token` file

---

MIT License
