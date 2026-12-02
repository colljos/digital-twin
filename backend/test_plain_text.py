import unittest

from plain_text import to_plain_text


class PlainTextTests(unittest.TestCase):
    def test_preserves_markdown_structure_and_normalizes_spacing(self):
        response = """## Focus

**In 2026, I am exploring AI.**

1. **Completed training:** LLM engineering and RAG.

- Hands-on work with `Embabel`.


I can [expand on these projects](https://example.com)."""

        self.assertEqual(
            to_plain_text(response),
            "## Focus\n\n**In 2026, I am exploring AI.**\n\n"
            "1. **Completed training:** LLM engineering and RAG.\n\n"
            "- Hands-on work with `Embabel`.\n\n"
            "I can [expand on these projects](https://example.com).",
        )

    def test_preserves_unmatched_markdown_delimiters(self):
        self.assertEqual(to_plain_text("Unexpected ** emphasis"), "Unexpected ** emphasis")


if __name__ == "__main__":
    unittest.main()