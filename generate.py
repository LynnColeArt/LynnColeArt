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


BASE = f"https://github.com/{OWNER}/{OWNER}/blob/main"


def classify(repos, sections):
    if not repos or len({r["name"] for r in repos}) != len(repos):
        raise ValueError("Empty inventory or duplicate results from GitHub")

    index = {}
    for section, names in sections.items():
        for name in names:
            if name in index:
                raise ValueError(f"Duplicate classification for {name}")
            index[name] = section

    groups = {key: [] for key in [*sections, "Needs classification", "Forks", "Archived"]}
    for r in repos:
        group = index.get(r["name"], "Needs classification")
        if r["archived"]:
            group = "Archived"
        elif r["fork"]:
            group = "Forks"
        groups[group].append(r)
    return {title: rows for title, rows in groups.items() if rows}


def anchor(title):
    return title.lower().replace(" ", "-").replace(",", "")


def alphabetical(title, column, entries):
    buckets = {}
    for key in sorted(entries, key=str.casefold):
        initial = key[0].upper()
        letter = initial if initial.isalpha() else "Numbers"
        buckets.setdefault(letter, []).append(entries[key])
    lines = [f"# {title}", "", f"[Subject index](https://github.com/{OWNER}) · "
             f"[Full catalog]({BASE}/CATALOG.md)", "",
             " · ".join(f"[{k}](#{anchor(k)})" for k in buckets)]
    for letter, rows in buckets.items():
        lines.extend(["", f"## {letter}", "", column, "--- | ---", *rows])
    return "\n".join(lines) + "\n"


def render(repos, config):
    repos = sorted(repos, key=lambda r: r["name"].casefold())
    groups = classify(repos, config["sections"])
    sections = {r["name"]: title for title, rows in groups.items() for r in rows}
    status = dict(config.get("status", {}))
    for r in repos:
        if r["archived"]:
            status[r["name"]] = "Archived"
        elif sections[r["name"]] == "Discontinued projects":
            status[r["name"]] = "Discontinued"
        elif r["fork"]:
            status[r["name"]] = "Fork"

    def link(r):
        name = r["name"]
        note = f" ({status[name]})" if name in status else ""
        return f"[{name}]({r['html_url']}){note}"

    def summary(r):
        return cell(config["summaries"].get(r["name"]) or r["description"] or "—")

    topics = {}
    projects = {}
    for r in repos:
        projects[r["name"]] = f"{link(r)} | {summary(r)}"
        for topic in sorted(r["topics"]):
            topics.setdefault(topic, []).append(link(r))

    nav = (f"[Projects A–Z]({BASE}/PROJECTS.md) · [Topics A–Z]({BASE}/TOPICS.md) · "
           f"[Full catalog]({BASE}/CATALOG.md)")
    profile = [
        "# Lynn Cole", "",
        config.get("introduction", "").strip(), "",
        "## Index of public repositories", "", nav, "",
        "The subject index assigns each repository to one principal area. "
        "The topic index lists repositories under their assigned GitHub topics.", "",
        "Subject | Scope | Repositories", "--- | --- | ---:",
    ]
    catalog = ["# Public project catalog", "", nav, "",
               f"{len(repos)} public repositories excluding this index. "
               "Language is GitHub’s primary language.", ""]
    for title, rows in groups.items():
        slug = anchor(title)
        catalog.append(f"- [{title}](#{slug}) ({len(rows)})")
        if title in ("Discontinued projects", "Forks", "Archived"):
            continue
        scope = config.get("scope", {}).get(title, "Pending editorial review")
        profile.append(f"[{title}]({BASE}/CATALOG.md#{slug}) | {cell(scope)} | {len(rows)}")
    profile.extend(["", " · ".join(f"[{t} ({len(groups[t])})]({BASE}/CATALOG.md#{anchor(t)})"
                                  for t in ("Discontinued projects", "Forks", "Archived") if t in groups)])
    if config.get("notes"):
        profile.extend(["", "## Project status", "", config["notes"].strip()])
    for title, rows in groups.items():
        catalog.extend(["", f"## {title}", "", "Project | Language | Description | Topics",
                        "--- | --- | --- | ---"])
        for r in rows:
            tags = ", ".join(sorted(r["topics"])) or "—"
            catalog.append(f"{link(r)} | {r['language'] or '—'} | {summary(r)} | {tags}")

    return {
        "README.md": "\n".join(profile).rstrip() + "\n",
        "CATALOG.md": "\n".join(catalog) + "\n",
        "PROJECTS.md": alphabetical("Projects A–Z", "Project | Description", projects),
        "TOPICS.md": alphabetical("Topics A–Z", "GitHub topic | Projects",
                                  {tag: tag + " | " + " · ".join(links) for tag, links in topics.items()}),
    }


if __name__ == "__main__":
    config = tomllib.loads((ROOT / "catalog.toml").read_text())
    for filename, content in render(inventory(), config).items():
        (ROOT / filename).write_text(content)
