import unittest

from src.repo_slug import normalize_repo_slug


class NormalizeRepoSlugTests(unittest.TestCase):
    def test_normalized_slug_is_unchanged(self) -> None:
        self.assertEqual(normalize_repo_slug("octo-org/hello-world"), "octo-org/hello-world")

    def test_https_url_is_normalized(self) -> None:
        self.assertEqual(
            normalize_repo_slug("https://github.com/octo-org/hello-world.git"),
            "octo-org/hello-world",
        )

    def test_ssh_url_is_normalized(self) -> None:
        self.assertEqual(
            normalize_repo_slug("ssh://git@github.com/octo-org/hello-world.git"),
            "octo-org/hello-world",
        )

    def test_non_github_url_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "only github.com"):
            normalize_repo_slug("https://example.com/octo-org/hello-world.git")

    def test_malformed_slug_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "owner/repository"):
            normalize_repo_slug("octo-org")


if __name__ == "__main__":
    unittest.main()
