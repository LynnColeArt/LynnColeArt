"""Rebuild CATALOG.md from public GitHub metadata and editorial sections."""
import html
import json
from pathlib import Path
import re
import subprocess
import tomllib

ROOT = Path(__file__).resolve().parent
OWNER = "LynnColeArt"


def inventory():
    # The public user endpoint excludes private repositories even with a personal token.
    raw = subprocess.check_output([
        "gh", "api", "--paginate", "--jq", ".[]",
        f"users/{OWNER}/repos?type=owner&sort=full_name&per_page=100",
    ])
    return [r for r in map(json.loads, raw.splitlines())
            if r["visibility"] == "public" and r["owner"]["login"] == OWNER
            and r["name"].lower() != OWNER.lower()]


def cell(value):
    plain = html.escape(" ".join(value.split()), quote=False)
    return re.sub(r"([\\|`*_[\]~])", r"\\\1", plain)


def render(repos, config):
    sections = config["sections"]
    index = {}
    for section, names in sections.items():
        for name in names:
            if name in index:
                raise ValueError(f"Duplicate classification for {name}")
            index[name] = section

    groups = {key: [] for key in [*sections, "Needs classification", "Forks", "Archived"]}
    for repo in sorted(repos, key=lambda r: r["name"].casefold()):
        name = repo["name"]
        group = index.get(name, "Needs classification")
        if repo["archived"]:
            group = "Archived"
        elif repo["fork"]:
            group = "Forks"
        groups[group].append(repo)

    if not repos or len({r["name"] for r in repos}) != len(repos):
        raise ValueError("Empty inventory or duplicate results from GitHub")

    lines = ["# Public project catalog", "",
             f"[Profile](https://github.com/{OWNER}) · {len(repos)} repositories excluding the profile itself.",
             "Archived forks appear under Archived. Language is GitHub’s primary language.", ""]
    for title, rows in groups.items():
        if rows:
            anchor = title.lower().replace(" ", "-").replace(",", "")
            lines.append(f"- [{title}](#{anchor}) ({len(rows)})")
    for title, rows in groups.items():
        if not rows:
            continue
        lines.extend(["", f"## {title}", "", "Project | Language | Description | Topics",
                      "--- | --- | --- | ---"])
        for r in rows:
            name = r["name"]
            summary = config["summaries"].get(name) or r["description"] or "—"
            topics = ", ".join(sorted(r["topics"])) or "—"
            lines.append(f"[{name}]({r['html_url']}) | {r['language'] or '—'} | {cell(summary)} | {topics}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    config = tomllib.loads((ROOT / "catalog.toml").read_text())
    catalog = render(inventory(), config)
    (ROOT / "CATALOG.md").write_text(catalog)
