import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from markdown_parser import split_nodes_delimiter


class TestMarkdownParser(unittest.TestCase):
    def test_eq_code(self):
        list1 = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ]
        list2 = split_nodes_delimiter(
            [TextNode("This is text with a `code block` word", TextType.TEXT)],
            "`",
            TextType.CODE,
        )
        self.assertEqual(list1, list2)

    def test_eq_double_code(self):
        list1 = [
            TextNode("This is text with 2 ", TextType.TEXT),
            TextNode("code blocks", TextType.CODE),
            TextNode(". Here comes the second: ", TextType.TEXT),
            TextNode("print('Hello world!')", TextType.CODE),
            TextNode("", text_type= TextType.TEXT),
        ]
        list2 = split_nodes_delimiter(
            [TextNode("This is text with 2 `code blocks`. Here comes the second: `print('Hello world!')`", TextType.TEXT)],
            "`",
            TextType.CODE,
        )
        self.assertEqual(list1, list2)

    def test_eq_italic(self):
        list1 = [
            TextNode("This is a text with an ", TextType.TEXT),
            TextNode("Italic", TextType.ITALIC),
            TextNode(" word.", TextType.TEXT),
        ]
        list2 = split_nodes_delimiter(
            [TextNode("This is a text with an _Italic_ word.", TextType.TEXT)],
            "_",
            TextType.ITALIC,
        )
        self.assertEqual(list1, list2)
        

    def test_eq_bold(self):
        list1 = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("BOLD", TextType.BOLD),
            TextNode(" statement!", TextType.TEXT),
        ]
        list2 = split_nodes_delimiter(
            [TextNode("This is a **BOLD** statement!", TextType.TEXT)],
            "**",
            TextType.BOLD,
        )
        self.assertEqual(list1, list2)







if __name__ == "__main__":
    unittest.main()
