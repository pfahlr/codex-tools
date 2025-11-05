# codex-tools/github/issue_manager.py

import subprocess
from github_client import GitHubClient

class IssueManager:
    def __init__(self, github_client: GitHubClient):
        self.github = github_client

    def list_open_issues(self, repo_full_name, label=None):
        repo = self.github.get_repo(repo_full_name)
        issues = self.github.get_issues(repo, state='open', label=label)
        for issue in issues:
            print(f"#{issue.number}: {issue.title}")

    def resolve_issue_with_codex(self, repo_full_name, issue_number):
        repo = self.github.get_repo(repo_full_name)
        issue = self.github.get_issue(repo, issue_number)
        print(f"🛠 Resolving issue #{issue.number}: {issue.title}")

        prompt = f"Fix the following issue in the codebase:\n\n{issue.title}\n\n{issue.body}"

        try:
            subprocess.run(["codex", "--full-auto", prompt], check=True)
        except subprocess.CalledProcessError as e:
            print("❌ Codex failed to resolve issue.", e)
            return

        print("✅ Codex finished. You may now review and commit manually or use close-issue to finalize.")

    def close_issue(self, repo_full_name, issue_number, commit_hash):
        repo = self.github.get_repo(repo_full_name)
        issue = self.github.get_issue(repo, issue_number)

        comment = f"✅ Issue fixed in commit `{commit_hash}`."
        self.github.comment_on_issue(issue, comment)
        self.github.close_issue(issue)
        print(f"🧹 Closed issue #{issue.number}.")
