# codex-tools/github/github_client.py

from github import Github

class GitHubClient:
    def __init__(self, token):
        self.client = Github(token)

    def get_repo(self, full_name):
        return self.client.get_repo(full_name)

    def get_open_prs(self, repo):
        return repo.get_pulls(state='open')

    def get_reviews(self, pr):
        return pr.get_reviews()

    def get_comments(self, pr):
        return pr.get_review_comments()

    def create_issue(self, repo, title, body, labels=None):
        return repo.create_issue(title=title, body=body, labels=labels or [])

    def get_issues(self, repo, state='open', label=None):
        if label:
            return repo.get_issues(state=state, labels=[repo.get_label(label)])
        return repo.get_issues(state=state)

    def get_issue(self, repo, number):
        return repo.get_issue(number=number)

    def comment_on_issue(self, issue, comment):
        issue.create_comment(comment)

    def close_issue(self, issue):
        issue.edit(state='closed')
