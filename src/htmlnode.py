class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = [] if children is None else children
        self.props = {} if props is None else props
    
    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        html = ""
        for key, value in self.props.items():
            html += " " + key + "=\"" + value + "\""
        return html
    
    def __repr__(self):
        return f"HTML({self.tag}, {self.value}, {self.children}, {self.props})"
    
class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, props=props)
    
    def to_html(self):
        if not self.value:
            raise ValueError
        if not self.tag:
            return self.value
        html = "<" + self.tag + self.props_to_html() + ">"
        html += self.value
        html += "</" + self.tag + ">"
        return html
    
    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
    
class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, children=children, props=props)

    def to_html(self):
        if not self.tag:
            raise ValueError("Invalid. No tag")
        if not self.children:
            raise ValueError("Invalid. No children")
        html = "<" + self.tag + self.props_to_html() + ">" 
        for child in self.children:
            html += child.to_html()
        html += "</" + self.tag + ">"
        return html

    
