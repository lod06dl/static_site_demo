import unittest

from htmlnode import HTMLNode, LeafNode


class TestHtmlNode(unittest.TestCase):
    def test_eq_empty(self):
        node = HTMLNode()
        node2 = HTMLNode()
        self.assertEqual(node, node2)

    def test_eq_props(self):
        node = HTMLNode(props={"href": "www.google.com"})
        node2 = HTMLNode(props={"href": "www.google.com"})
        self.assertEqual(node, node2)

    def test_eq_tag(self):
        node = HTMLNode(tag="p")
        node2 = HTMLNode(tag="p")
        self.assertEqual(node, node2)

    def test_noteq_tag(self):
        node = HTMLNode(tag="p")
        node2 = HTMLNode(tag="a")
        self.assertNotEqual(node, node2)

    def test_noteq_props(self):
        node = HTMLNode(props={"href": "www.google.com"})
        node2 = HTMLNode(props={"href": "www.google.fr"})
        self.assertNotEqual(node, node2)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(), '<a href="https://www.google.com">Click me!</a>'
        )


if __name__ == "__main__":
    unittest.main()
