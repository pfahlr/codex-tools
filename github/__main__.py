# codex-tools/github/__main__.py

import argparse
from github.github_client import GitHubClient
from github.issue_manager import IssueManager
from github.review_parser import ReviewParser
from github.utils import load_token, log


def main():
    parser = argparse.ArgumentParser(description="codex-github - GitHub bridge for Codex automation")
    subparsers = parser.add_subparsers(dest="command")

    # reviews-to-issues
    r2i = subparsers.add_parser("reviews-to-issues", help="Convert code review comments into GitHub issues")
    r2i.add_argument("--repo", required=True, help="GitHub repository in the form owner/repo")
    r2i.add_argument("--token", help="GitHub personal access token")

    # list-issues
    list_issues = subparsers.add_parser("list-issues", help="List open GitHub issues")
    list_issues.add_argument("--repo", required=True)
    list_issues.add_argument("--label", help="Filter by label")

    # resolve-issue
    resolve = subparsers.add_parser("resolve-issue", help="Run Codex to resolve an issue")
    resolve.add_argument("--repo", required=True)
    resolve.add_argument("--issue", type=int, required=True)

    # close-issue
    close = subparsers.add_parser("close-issue", help="Close an issue with commit reference")
    close.add_argument("--repo", required=True)
    close.add_argument("--issue", type=int, required=True)
    close.add_argument("--commit", required=True)

    args = parser.parse_args()
    token = load_token(args.token)

    github = GitHubClient(token)
    issues = IssueManager(github)
    reviews = ReviewParser(github)

    if args.command == "reviews-to-issues":
        reviews.convert_reviews_to_issues(args.repo)

    elif args.command == "list-issues":
        issues.list_open_issues(args.repo, label=args.label)

    elif args.command == "resolve-issue":
        issues.resolve_issue_with_codex(args.repo, args.issue)

    elif args.command == "close-issue":
        issues.close_issue(args.repo, args.issue, args.commit)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
