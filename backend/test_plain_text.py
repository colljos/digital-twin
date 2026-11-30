import unittest

from plain_text import to_plain_text


class PlainTextTests(unittest.TestCase):
    def test_removes_markdown_from_chat_response(self):
        response = """## Focus

**In 2026, I am exploring AI.**

1. **Completed training:** LLM engineering and RAG.
- Hands-on work with `Embabel`.
> I can expand on these projects.
---"""

        self.assertEqual(
            to_plain_text(response),
            "Focus\n\nIn 2026, I am exploring AI.\n\n"
            "Completed training: LLM engineering and RAG.\n"
            "Hands-on work with Embabel.\nI can expand on these projects.",
        )

    def test_removes_unmatched_bold_markers(self):
        self.assertEqual(to_plain_text("Unexpected ** emphasis"), "Unexpected emphasis")


if __name__ == "__main__":
    unittest.main()