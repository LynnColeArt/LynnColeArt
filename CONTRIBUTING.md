# Maintaining the guide

Edit catalog.toml to change the profile introduction, subject scopes, summaries and status notes. README.md, PROJECTS.md, TOPICS.md and CATALOG.md are generated together. The topic index uses public GitHub topics.

The catalog refreshes daily at 06:27 UTC, on changes to its inputs on main, or through **Actions → Refresh catalog → Run workflow**. New public originals appear under **Needs classification**. Add the exact repository name to one section in catalog.toml. Remove obsolete names after a rename or transfer. Summaries override GitHub descriptions, so use them sparingly.

To preview with Python 3.11+ and an authenticated GitHub CLI, run:

```sh
python3 generate.py
git diff -- "*.md"
```

The generator only reads public metadata. It never edits repository topics. Archived repositories take precedence over forks, and both take precedence over editorial classifications. The catalog excludes this profile repository.
