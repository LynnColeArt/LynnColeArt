# Maintaining the guide

Edit README.md for the profile. Use absolute links so they work on the profile and in the repository.

The catalog refreshes daily at 06:27 UTC, on changes to its inputs on main, or through **Actions → Refresh catalog → Run workflow**. New public originals appear under **Needs classification**. Add the exact repository name to one section in catalog.toml. Remove obsolete names after a rename or transfer. Summaries override GitHub descriptions, so use them sparingly.

To preview with Python 3.11+ and an authenticated GitHub CLI, run:

```sh
python3 generate.py
git diff -- CATALOG.md
```

The generator only reads public metadata. It never edits repository topics. Archived repositories take precedence over forks, and both take precedence over editorial classifications. The catalog excludes this profile repository.
