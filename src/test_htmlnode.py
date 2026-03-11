import unittest

from htmlnode import HTMLNode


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

if __name__ == "__main__":
    unittest.main()