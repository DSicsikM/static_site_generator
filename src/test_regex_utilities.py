import unittest
from regex_utilities import (
    extract_markdown_images, 
    extract_markdown_links, 
    split_nodes_image, 
    split_nodes_link, 
    text_to_textnodes,
    split_nodes_delimiter
)
from textnode import TextNode, TextType

class TestRegexUtilities(unittest.TestCase):
    def test_extract_markdown_images(self):
        text = "![image1](url1) ![image2](url2)"
        expected_output = [("image1", "url1"), ("image2", "url2")]
        self.assertEqual(extract_markdown_images(text), expected_output)

    def test_extract_markdown_images_skips_link_urls(self):
        text = "![image](image-url) [link](link-url)"
        self.assertEqual(extract_markdown_images(text), [("image", "image-url")])

    def test_extract_markdown_links(self):
        text = "[link1](url1) [link2](url2)"
        expected_output = [("link1", "url1"), ("link2", "url2")]
        self.assertEqual(extract_markdown_links(text), expected_output)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_split_images_2(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another some other text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another some other text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_3(self):
        node = TextNode(
            "This is text with NO IMAGE",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with NO IMAGE", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_4(self):
        node = TextNode(
            "This isnt even text anymore!",
            TextType.CODE,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This isnt even text anymore!", TextType.CODE),
            ],
            new_nodes,
        )

    def test_split_images_preserves_exclamation_marks_in_text(self):
        node = TextNode("Give me a call anytime!", TextType.TEXT)
        self.assertEqual(split_nodes_image([node]), [node])

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )

    def test_split_links_2(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and some other text",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and some other text", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_3(self):
        node = TextNode(
            "This is text with NO LINK",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with NO LINK", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_4(self):
        node = TextNode(
            "This isnt even text anymore!",
            TextType.CODE,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This isnt even text anymore!", TextType.CODE),
            ],
            new_nodes,
        )
    def test_text_to_textnodes(self):
        correct_transformation = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        nodes = text_to_textnodes("This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)")
        self.assertEqual(nodes,correct_transformation)

    def test_text_to_textnodes_preserves_plain_exclamation_marks(self):
        self.assertEqual(
            text_to_textnodes("Give me a call anytime!"),
            [TextNode("Give me a call anytime!", TextType.TEXT)],
        )

    def test_delim_bold_and_italic(self):
        node = TextNode("**bold** and _italic_", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
        self.assertEqual(
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
            ],
            new_nodes,
        )
        
if __name__ == "__main__":
    unittest.main()