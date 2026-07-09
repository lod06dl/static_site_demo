from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    l_text_nodes = []
    for node in old_nodes:
        if not node.text_type == TextType.TEXT:
            l_text_nodes.append(node)
        else:
            l = node.text.split(delimiter)
            if len(l) % 2 == 1:
                for i, block in enumerate(l):
                    if i % 2 == 1:
                        l_text_nodes.append(TextNode(block, text_type))
                    else:
                        l_text_nodes.append(TextNode(block, TextType.TEXT))

            else:
                raise Exception("Invalid Markdown, delimiter not closed")

    return l_text_nodes
