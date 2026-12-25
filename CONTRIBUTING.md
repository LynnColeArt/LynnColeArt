# Maintaining the guide

Edit catalog.toml to change the profile introduction, subject scopes, summaries and status notes. README.md, PROJECTS.md, TOPICS.md and CATALOG.md are generated together. The topic index uses public GitHub topics.

The catalog refreshes daily at 06:27 UTC, on changes to its inputs on main, or through **Actions → Refresh catalog → Run workflow**. New public originals appear under **Needs classification**. Add the exact repository name to one section in catalog.toml. Remove obsolete names after a rename or transfer.

## Reviewing descriptions

Each entry in `[summaries]` uses the exact repository name. Both project indexes use this text in preference to the GitHub description. New repositories use the GitHub description until reviewed.

Read the default branch README and its implementation status section. Check the source tree or API documentation when the README is missing or incomplete. Describe the computational problem, method and relevant limits in one or two sentences. Distinguish a proposal from a working implementation and a research target from a measured result. For forks, attribute changes to the fork only when documented. Revisit the summary when the implementation changes.

To preview with Python 3.11+ and an authenticated GitHub CLI, run:

```sh
python3 generate.py
git diff -- "*.md"
```

The generator only reads public metadata. It never edits repository topics. Archived repositories take precedence over forks, and both take precedence over editorial classifications. The catalog excludes this profile repository.
