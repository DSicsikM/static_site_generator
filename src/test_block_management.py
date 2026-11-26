import unittest
from block_management import block_to_block_type, extract_title, markdown_to_blocks

class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        correct_transformation: list[str] = [
                        "This is **bolded** paragraph",
                        "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                        "- This is a list\n- with items",
                    ]
        self.assertEqual(list(correct_transformation),list(blocks))

    def test_markdown_to_blocks_2(self):
            md = """
    # This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.

- This is the first list item in a list block
- This is a list item
- This is another list item
    """
            blocks = markdown_to_blocks(md)
            correct_transformation: list[str] = [
                            "# This is a heading",
                            "This is a paragraph of text. It has some **bold** and _italic_ words inside of it.",
                            "- This is the first list item in a list block\n- This is a list item\n- This is another list item",
                        ]
            self.assertEqual(list(correct_transformation),list(blocks))

    def test_block_to_block_type(self):
        test_cases = [
            ("This is a paragraph", "PARAGRAPH"),
            ("# This is a heading", "HEADING"),
            ("```\nThis is code\n```", "CODE"),
            ("```\nThis is the first line\nAnd the second line\n```", "CODE"),
            ("> This is a quote", "QUOTE"),
            ("- This is an unordered list item", "UNORDERED_LIST"),
            ("1. This is an ordered list item", "ORDERED_LIST"),
        ]
        for block, expected_type in test_cases:
            with self.subTest(block=block):
                block_type = block_to_block_type(block)
                self.assertEqual(block_type.name, expected_type)

class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        markdown = "# Page title\n\nThis is a paragraph."

        self.assertEqual(extract_title(markdown), "Page title")

    def test_extract_title_skips_non_h1_headings(self):
        markdown = "## Section heading\n\n# Page title"

        self.assertEqual(extract_title(markdown), "Page title")

    def test_extract_title_returns_first_h1(self):
        markdown = "# First title\n\n# Second title"

        self.assertEqual(extract_title(markdown), "First title")

    def test_extract_title_raises_when_no_h1_exists(self):
        markdown = "## Only an h2 heading"

        with self.assertRaisesRegex(Exception, "No title found"):
            extract_title(markdown)

if __name__ == "__main__":
    unittest.main()