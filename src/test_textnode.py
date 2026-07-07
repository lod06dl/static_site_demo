import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_italic(self):
        node = TextNode("This is text", TextType.ITALIC)
        node2 = TextNode("This is text", TextType.ITALIC)
        self.assertEqual(node, node2)

    def test_eq_url(self):
        node = TextNode("This is text", TextType.ITALIC, url="https://www.google.com")
        node2 = TextNode("This is text", TextType.ITALIC, url="https://www.google.com")
        self.assertEqual(node, node2)


    def test_eq_empty(self):
        node = TextNode("", TextType.PLAIN)
        node2 = TextNode("", TextType.PLAIN)
        self.assertEqual(node, node2)

    def test_diff_types(self):
        node = TextNode("This is text", TextType.PLAIN)
        node2 = TextNode("This is text", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_diff_texts(self):
        node = TextNode("This is text", TextType.PLAIN)
        node2 = TextNode("This a different text", TextType.PLAIN)
        self.assertNotEqual(node, node2)

    def test_diff_urls(self):
        node = TextNode("This is text", TextType.PLAIN)
        node2 = TextNode("This is text", TextType.PLAIN, url="https://www.google.com")
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
