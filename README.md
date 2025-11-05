# 🛠️ Codex Tools

A growing collection of automation tools and CLI integrations designed to enhance workflows powered by [Codex CLI](https://github.com/openai/codex). This repository is modular, testable, and optimized for power users building AI-assisted developer infrastructure.

---

## 📦 Modules

### 🔗 `codex-github/`
GitHub CLI bridge for Codex. Supports:
- Turning PR review comments into GitHub issues
- Resolving GitHub issues via Codex CLI
- Auto-closing issues and linking commits
- Sorting and managing open issues with label filters

🔗 See [`codex-github/README.md`](codex-github/README.md) for complete usage.

---

### 🚀 `run_codex_tasks.sh`

Smart task runner for Codex CLI using YAML task specifications.
- Runs sequential Codex development tasks (from `codex/TASKS/*.yaml`)
- Manages session logs and task success detection
- Supports auto-commit of results and rollback logging
- Works with `tmux` for multi-terminal workflows

#### ✅ Usage Example
```bash
./run_codex_tasks.sh \
  --task-list codex/TASKS/github_cli_todo.txt \
  --task-dir codex/TASKS \
  --log-dir codex/LOGS \
  --config ~/.codex/github_config.toml \
  --auto-commit
```

🧪 Tasks are listed in a plain text file (one per line). Supports optional `.yaml` extension. Output is saved to timestamped logs.

---

## 📁 Structure

```
codex-tools/
├── codex-github/             # GitHub Codex agent module
├── run_codex_tasks.sh        # Task execution script
├── codex/TASKS/              # Codex CLI task YAMLs
├── codex/LOGS/               # Codex run and task logs
├── CODEX_TODO.md             # Task execution order
├── AGENTS.md                 # Testing & validation blueprint
└── README.md                 # You are here
```

---

## 🧪 Development Philosophy

- **TDD First**: Tasks are written with tests in mind
- **Codex-First**: Everything is built with and for Codex CLI
- **Composable**: Every module is independently usable
- **Extensible**: More tooling modules can be added under root

---

## 🔮 Coming Soon
- `codex-docs` — Generate docs from code and comments
- `codex-cloud` — Integrate with Codex Cloud prompts
- `codex-bugs` — Bug triage from logs & test failures

---

## 📜 License
MIT
