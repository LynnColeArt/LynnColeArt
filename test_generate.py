import unittest

from generate import render


def project(name, **flags):
    return dict(name=name, html_url=f"https://github.com/LynnColeArt/{name}",
                description="A | B", topics=flags.pop("topics", []), language=None,
                **{"fork": False, "archived": False, **flags})


class CatalogTests(unittest.TestCase):
    config = {"sections": {"Tools": ["known"]}, "summaries": {}}

    def test_new_projects_and_archived_forks(self):
        repos = [project("known"), project("new"), project("old", fork=True, archived=True)]
        text = render(repos, self.config)["CATALOG.md"]
        self.assertIn("## Needs classification\n", text)
        self.assertIn("[new]", text.split("## Needs classification")[1].split("## Archived")[0])
        self.assertNotIn("## Forks", text)
        self.assertIn("[old]", text.split("## Archived")[1])
        self.assertEqual(text.count(r"A \| B"), 3)
        self.assertEqual(render(repos, self.config), render(repos[::-1], self.config))

    def test_topics_and_status_survive_refresh(self):
        config = {"sections": {"Discontinued projects": ["old"]},
                  "status": {"new": "Unfinished"}, "summaries": {}}
        pages = render([project("old", topics=["git"]), project("new", topics=["git"])], config)
        self.assertNotIn("[old]", pages["README.md"])
        for filename in ("PROJECTS.md", "TOPICS.md", "CATALOG.md"):
            self.assertIn("(Unfinished)", pages[filename])
            self.assertIn("(Discontinued)", pages[filename])
        self.assertEqual(pages["TOPICS.md"].count("git | "), 1)

    def test_profile_editorial_content(self):
        config = dict(self.config, introduction="Research scope", notes="Status update",
                      scope={"Tools": "Software engineering"})
        profile = render([project("known")], config)["README.md"]
        self.assertIn("Research scope", profile)
        self.assertIn("Status update", profile)
        self.assertIn("CATALOG.md#tools) | Software engineering | 1", profile)

    def test_reviewed_descriptions_override_metadata_in_both_indexes(self):
        config = dict(self.config, summaries={"known": "Reviewed summary."})
        pages = render([project("known")], config)
        for filename in ("PROJECTS.md", "CATALOG.md"):
            self.assertEqual(pages[filename].count("Reviewed summary."), 1)
            self.assertNotIn(r"A \| B", pages[filename])

    def test_invalid_inventory(self):
        for repos in ([], [project("x"), project("x")]):
            with self.assertRaises(ValueError):
                render(repos, self.config)

    def test_conflicting_sections(self):
        with self.assertRaises(ValueError):
            render([project("x")], {"sections": {"A": ["x"], "B": ["x"]}})


if __name__ == "__main__":
    unittest.main()
