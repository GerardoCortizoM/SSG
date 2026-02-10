class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children or []
        self.props = props or {}

    def __repr__(self):
        return f"HTMLNode( \
                tag={self.tag}, \
                value={self.value}, \
                children={self.children}, \
                props={self.props})"

    def to_html(self):
        raise NotImplementedError("to_html method is not implemented yet")

    def props_to_html(self):
        return " ".join(f'{k}="{v}"' for k, v in self.props.items())


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag, value=value, children=[], props=props)

    def to_html(self):
        if self.tag is None:
            return self.value
        props_str = " ".join(f'{k}="{v}"' for k, v in self.props.items())
        if props_str:
            props_str = " " + props_str
        return f"<{self.tag}{props_str}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode( \
                tag={self.tag}, \
                value={self.value}, \
                props={self.props})"


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("ParentNode must have a tag")
        if self.children is None:
            raise ValueError("ParentNode must have children")
        props_str = " ".join(f'{k}="{v}"' for k, v in self.props.items())
        if props_str:
            props_str = " " + props_str
        children_str = "".join(child.to_html() for child in self.children)
        return f"<{self.tag}{props_str}>{children_str}</{self.tag}>"

    def __repr__(self):
        return f"ParentNode( \
                tag={self.tag}, \
                children={self.children}, \
                props={self.props})"
