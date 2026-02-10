from textnode import TextType, TextNode
from htmlnode import HTMLNode


def main():
    node = HTMLNode(
        tag="div",
        props={"class": "test", "id": "test"},
        children=[
            TextNode("This is a text node", TextType.BOLD),
            TextNode("This is another text node", TextType.ITALIC)
        ]
    )
    print(node.__repr__())
    return True


main()
