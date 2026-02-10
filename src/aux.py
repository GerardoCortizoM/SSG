from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if isinstance(node, TextNode):
            parts = node.text.split(delimiter)
            if len(parts) % 2 == 0:
                raise ValueError(f"Invalid Markdown: {node.text}")
            for i, part in enumerate(parts):
                if part:
                    new_nodes.append(
                        TextNode(part, text_type if i % 2 == 1 else node.text_type))
        else:
            new_nodes.append(node)
    return new_nodes
