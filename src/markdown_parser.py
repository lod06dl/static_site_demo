from textnode import TextNode, TextType
import re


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

def extract_markdown_images(text):
    return re.findall(r"\!\[([^\]]+)\]\(([^\)]+)\)",text)

def extract_markdown_links(text):
    return re.findall(r"(?<!\!)\[([^\]]+)\]\(([^\)]+)\)",text)



def split_nodes_links(old_nodes: list[TextNode]) -> list[TextNode]:
    l_text_nodes = []
    for ond in old_nodes:
        txt = ond.text
        lnks = extract_markdown_links(txt)
        if lnks and (ond.text_type==TextType.TEXT):
            for lnk in lnks:
                sections = txt.split(f"[{lnk[0]}]({lnk[1]})", 1)
                if len(sections[0])>0:
                    l_text_nodes.append(TextNode(text=sections[0],text_type=TextType.TEXT))
                l_text_nodes.append(TextNode(text = lnk[0], text_type = TextType.LINK, url=lnk[1]))
                txt = sections[1]
            if len(txt)>0:
                l_text_nodes.append(TextNode(text=txt,text_type=TextType.TEXT))
        else:
            l_text_nodes.append(ond)
    return l_text_nodes


def split_nodes_images(old_nodes: list[TextNode]) -> list[TextNode]:
    l_text_nodes = []
    for ond in old_nodes:
        txt = ond.text
        lnks = extract_markdown_images(txt)
        if lnks and (ond.text_type==TextType.TEXT):
            for lnk in lnks:
                sections = txt.split(f"![{lnk[0]}]({lnk[1]})", 1)
                if len(sections[0])>0:
                    l_text_nodes.append(TextNode(text=sections[0],text_type=TextType.TEXT))
                l_text_nodes.append(TextNode(text = lnk[0], text_type = TextType.IMAGE, url=lnk[1]))
                txt = sections[1]
            if len(txt)>0:
                l_text_nodes.append(TextNode(text=txt,text_type=TextType.TEXT))
        else:
            l_text_nodes.append(ond)
    return l_text_nodes


def text_to_textnodes(txt):
    lst=[TextNode(txt, TextType.TEXT)]
    for delimiter, text_type in [("**", TextType.BOLD), ("_", TextType.ITALIC), ("`", TextType.CODE)]:
        lst = split_nodes_delimiter(lst, delimiter, text_type)
    lst = split_nodes_images(lst)
    lst = split_nodes_links(lst)
    return lst


def markdown_to_blocks(markdown):
    l_mkdn = markdown.split('\n\n')
    l_mkdn = [re.sub(r'\n\s+','\n',blck.strip()) for blck in l_mkdn if blck.strip() != ""]
    return(l_mkdn)