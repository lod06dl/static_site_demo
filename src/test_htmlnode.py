import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType, text_node_to_html_node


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

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_mult_children(self):
        child_1 = LeafNode("b", "Bold text")
        child_2 = LeafNode(None, "Normal text")
        child_3 = LeafNode("i", "italic text")
        child_4 = LeafNode(None, "Normal text")
        parent = ParentNode("p", [child_1, child_2, child_3, child_4])
        self.assertEqual(
            parent.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>",
        )

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text_bold(self):
        node = TextNode("This is a bold statement!", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold statement!")

    def test_text_italic(self):
        node = TextNode("This is italic", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is italic")

    def test_text_italic(self):
        node = TextNode("print('hello world!')", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "print('hello world!')")

    def test_text_link(self):
        node = TextNode(
            text="My site", url="www.livionline.me", text_type=TextType.LINK
        )
        html_node = text_node_to_html_node(node)
        self.assertEqual(
            html_node,
            HTMLNode(value="My site", tag="a", props={"href": "www.livionline.me"}),
        )


if __name__ == "__main__":
    unittest.main()
