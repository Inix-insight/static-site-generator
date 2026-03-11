import unittest

from htmlnode import HTMLNode, LeafNode

class TestTextNode(unittest.TestCase):
    def test_empty_props(self):
        node = HTMLNode("a", "heading 1")
        expected = ""
        self.assertEqual(node.props_to_html(), expected)
        
    def test_props(self):
        node = HTMLNode("a", "link", props={"href": "https://www.google.com"})
        expected = " href=\"https://www.google.com\""
        self.assertEqual(node.props_to_html(), expected)

    def test_multiple_props(self):
        node = HTMLNode("a", "link", props={"href": "https://www.google.com", "target": "_blank",})
        expected = " href=\"https://www.google.com\" target=\"_blank\""
        self.assertEqual(node.props_to_html(), expected)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html(self):
        node = LeafNode("", "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), "<a href=\"https://www.google.com\">Click me!</a>")

    

if __name__ == "__main__":
    unittest.main()