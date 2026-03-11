import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_neq_text(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a different text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
    
    def test_no_url(self):
        node = TextNode("This is a text node, no url", TextType.BOLD)
        expected = None
        self.assertEqual(node.url, expected)
    
    def test_text_type_diff(self):
        node = TextNode("This is a text node, no url", TextType.BOLD) 
        node2 = TextNode("This is a text node, url", TextType.LINK, "https://boot.dev")
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()