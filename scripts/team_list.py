#!/usr/bin/env python3
"""Print the Jupyter AI maintainers as MyST Markdown for the docs.

The output uses sphinx-design's ``grid`` and ``grid-item-card`` directives
with colon fences, so ``conf.py`` needs::

    extensions = ["myst_parser", "sphinx_design", ...]
    myst_enable_extensions = ["colon_fence", ...]
"""

import os
import sys

import requests

ORG = "jupyterlab"
TEAM = "jupyter-ai-admin"
API = "https://api.github.com"

AVATAR_SIZE = 200  # pixels; GitHub serves a square image of this size

# Columns at the xs, sm, md and lg breakpoints.
GRID_OPEN = """(jupyter-ai-maintainers)=

### Jupyter AI Maintainers

::::{grid} 2 3 4 4
:gutter: 3
"""

GRID_CLOSE = "::::"

CARD_TEMPLATE = """
:::{{grid-item-card}} {display_name}
:link: https://github.com/{login}
:img-top: {avatar_url}&s={size}
:img-alt: Avatar picture of @{login}
:text-align: center
:class-card: team-member

@{login}
:::"""


def make_session():
    token = os.environ.get("GH_TOKEN")
    if not token:
        sys.exit(
            "No token found. Please export a GH_TOKEN with permission "
            "to read team members."
        )
    session = requests.Session()
    session.headers.update(
        {
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }
    )
    return session


def get(session, url, params=None):
    """GET a URL and stop with GitHub's own error message on any failure."""
    resp = session.get(url, params=params, timeout=30)
    if not resp.ok:
        sys.exit(f"GitHub API returned {resp.status_code} for {url}:\n{resp.text}")
    return resp


def team_members(session):
    """Return every member of the team (all pages), sorted by login."""
    url = f"{API}/orgs/{ORG}/teams/{TEAM}/members"
    params = {"per_page": 100}
    members = []
    while url:
        resp = get(session, url, params)
        members.extend(resp.json())
        url = resp.links.get("next", {}).get("url")
        params = None  # the "next" URL already carries the query string
    return sorted(members, key=lambda m: m["login"].lower())


def render_member(session, member):
    profile = get(session, member["url"]).json()
    return CARD_TEMPLATE.format(
        login=member["login"],
        avatar_url=member["avatar_url"],
        size=AVATAR_SIZE,
        display_name=profile["name"] or f"@{member['login']}",
    )


def main():
    session = make_session()
    members = team_members(session)
    print(GRID_OPEN)
    for member in members:
        print(render_member(session, member))
    print()
    print(GRID_CLOSE)


if __name__ == "__main__":
    main()
