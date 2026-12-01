import os

import requests


def get_open_pull_requests(repository: str) -> list:
    token = os.environ["GH_TOKEN"]

    response = requests.get(
        f"https://api.github.com/repos/{repository}/pulls",
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
        },
        params={"state": "open", "per_page": 100},
        timeout=30,
    )

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":
    repository = os.environ["GITHUB_REPOSITORY"]

    pull_requests = get_open_pull_requests(repository)

    for pr in pull_requests:
        print(
            pr["number"],
            pr["title"],
            pr["head"]["ref"],
        )