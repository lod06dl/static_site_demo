import unittest
from textnode import TextNode, TextType, text_node_to_html_node
from markdown_parser import split_nodes_delimiter, extract_markdown_links, extract_markdown_images, split_nodes_links, split_nodes_images, text_to_textnodes
from markdown_parser import markdown_to_blocks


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
        
    def test_eq_image(self):
        text = "This is text with a ![rick roll!](https://i.imgur.com/aKaOqIh.gif) and ![obi@wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        img_sets = [("rick roll!", "https://i.imgur.com/aKaOqIh.gif"), ("obi@wan", "https://i.imgur.com/fJRm4Vk.jpeg")]       
        self.assertEqual(extract_markdown_images(text), img_sets)

    def test_eq_image(self):
        text = "This is text with a link [to boot dev!](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        link_sets = [("to boot dev!", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")]
        self.assertEqual(extract_markdown_links(text), link_sets)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_images([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links_straight(self):
        node = TextNode(
            "This is text with a link [to boot dev!](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev!", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )


    def test_split_links_with_ending(self):
        node = TextNode(
            "This is text with a link [to boot dev!](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)!",
            TextType.TEXT,
        )
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev!", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
                TextNode("!", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_links_no_start(self):
        node = TextNode(
            "[To boot dev!](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)!",
            TextType.TEXT,
        )
        new_nodes = split_nodes_links([node])
        self.assertListEqual(
            [
                TextNode("To boot dev!", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
                TextNode("!", TextType.TEXT),
            ],
            new_nodes,
        )
        

    def test_text_2_testnodes(self):
        txt = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        new_nodes = [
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
        self.assertListEqual(text_to_textnodes(txt),new_nodes)

    def test_markdown_to_blocks(self):
        md = """
            This is **bolded** paragraph

            This is another paragraph with _italic_ text and `code` here
            This is the same paragraph on a new line

            - This is a list
            - with items
        """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_excessive_new_lines(self):
        md = """
            This is **bolded** paragraph



            This is another paragraph with _italic_ text and `code` here
            This is the same paragraph on a new line

            - This is a list
            - with items
              


        """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )





if __name__ == "__main__":
    unittest.main()
