# GitHub PR Tracker

A read-only command-line tool for tracking public pull requests from the GitHub account signed in to the GitHub CLI. It reports public merges, open public PRs, open PRs with changes requested, and GitHub Developer Program membership.

## Run

Install Python 3 and the [GitHub CLI](https://cli.github.com/), then sign in to GitHub with `gh auth login`.

```sh
python3 pr-progress.py
python3 pr-progress.py --target 50
```

The public merge goal defaults to 100. The tracker uses GitHub's GraphQL search totals and the existing GitHub CLI session. It reads public PR counts and the signed-in account's membership status. It stores no credentials and makes no changes on GitHub. Search totals can lag recent activity.

For help with the tracker, open an issue in this repository.
