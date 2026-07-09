from typing import override
from collections.abc import Iterable


class HTMLNode:
    def __init__(
        self,
        tag: str | None = None,
        value: str | None = None,
        children: "HTMLNode | None" = None,
        props: dict | None = None,
    ):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    @override
    def __eq__(self, other):
        if (
            self.tag == other.tag
            and self.value == other.value
            and self.children == other.children
            and self.props == other.props
        ):
            return True

    def to_html(self) -> str:
        raise NotImplementedError("")

    def props_to_html(self) -> str:
        if not self.props:
            return ""

        return "".join([" " + k + '="' + v + '"' for k, v in self.props.items()])

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str | None, props: dict | None = None):
        super().__init__(tag=tag, value=value, props=props, children=None)

    def to_html(self) -> str:
        if not self.value:
            raise ValueError
        elif not self.tag:
            return self.value
        else:
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value},  {self.props})"


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: HTMLNode | list, props: dict | None = None):
        super().__init__(tag=tag, children=children, props=props, value=None)

    def to_html(self) -> str:
        if not self.tag:
            raise ValueError("No tag provided.")
        elif not self.children:
            raise ValueError("No children provided.")
        else:
            if isinstance(self.children, (list, tuple)):
                iter_child = [c.to_html() for c in self.children]
            else:
                iter_child = [self.children]
            return (
                f"<{self.tag}{self.props_to_html()}>{''.join(iter_child)}</{self.tag}>"
            )

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value},  {self.props})"
