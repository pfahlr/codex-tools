# codex-tools/github/review_parser.py

from github_client import GitHubClient

KEYWORDS = ["bug", "fix", "issue", "error", "fails", "broken", "fail"]

class ReviewParser:
    def __init__(self, github_client: GitHubClient):
        self.github = github_client

    def convert_reviews_to_issues(self, repo_full_name):
        repo = self.github.get_repo(repo_full_name)
        prs = self.github.get_open_prs(repo)

        for pr in prs:
            comments = self.github.get_comments(pr)
            for comment in comments:
                if any(kw in comment.body.lower() for kw in KEYWORDS):
                    title = comment.body.split(".\n")[0][:80] + "..."
                    body = f"From PR #{pr.number} by {comment.user.login}:\n\n{comment.body}"
                    issue = self.github.create_issue(repo, title=title, body=body, labels=["codex-auto"])
                    print(f"📝 Created issue #{issue.number} from PR comment.")
