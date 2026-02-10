from enum import Enum
from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    IMG = "img"
    LINK = "link"


class TextNode():
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def text_to_html(self):
        if self.text_type == TextType.TEXT:
            return LeafNode(tag=None, value=self.text)
        elif self.text_type == TextType.BOLD:
            return LeafNode(tag="b", value=self.text)
        elif self.text_type == TextType.ITALIC:
            return LeafNode(tag="i", value=self.text)
        elif self.text_type == TextType.CODE:
            return LeafNode(tag="code", value=self.text)
        elif self.text_type == TextType.IMG:
            return LeafNode(tag="img", value="", props={
                "src": self.url,
                "alt": self.text
            })
        elif self.text_type == TextType.LINK:
            return LeafNode(tag="a", value=self.text, props={
                "href": self.url
            })

    def __eq__(self, node):
        return all(
            [self.text_type == node.text_type,
             self.text == node.text,
             self.url == node.url]
        )

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
