"""Show public GitHub pull request activity for the signed-in gh account."""

import argparse
import json
import subprocess

QUERY = """
query($merged: String!, $opened: String!, $changes: String!) {
  viewer { login isDeveloperProgramMember }
  merged: search(type: ISSUE, query: $merged, first: 0) { issueCount }
  opened: search(type: ISSUE, query: $opened, first: 0) { issueCount }
  changes: search(type: ISSUE, query: $changes, first: 0) { issueCount }
}
"""


def github(*arguments):
    result = subprocess.run(
        ["gh", "api", "--hostname", "github.com", *arguments],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=int, default=100, help="public merge goal")
    args = parser.parse_args()
    if args.target < 1:
        parser.error("--target must be positive")

    try:
        login = github("user", "--jq", ".login").strip()
        base = f"is:pr is:public author:{login}"
        response = json.loads(github(
            "graphql", "-f", f"query={QUERY}",
            "-f", f"merged={base} is:merged",
            "-f", f"opened={base} is:open",
            "-f", f"changes={base} is:open review:changes_requested",
        ))["data"]
    except FileNotFoundError:
        parser.exit(1, "GitHub CLI (gh) is required.\n")
    except subprocess.CalledProcessError as error:
        parser.exit(1, error.stderr or "GitHub API request failed.\n")

    merged = response["merged"]["issueCount"]
    remaining = max(0, args.target - merged)
    print(f"{login} — {merged} public merges, {response['opened']['issueCount']} open public PRs")
    print(f"Public merge goal: {args.target} ({remaining} remaining)")
    print(f"Open PRs with changes requested: {response['changes']['issueCount']}")
    status = "member" if response["viewer"]["isDeveloperProgramMember"] else "unenrolled"
    print(f"GitHub Developer Program: {status}")


if __name__ == "__main__":
    main()
