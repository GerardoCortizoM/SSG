import unittest
from aux import split_nodes_delimiter
from textnode import TextNode, TextType


class TestSplitNodesDelimeter(unittest.TestCase):
    def test_case_middle(self):
        old_nodes = [TextNode("This is a *test* node", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "*", TextType.BOLD)
        self.assertEqual(len(new_nodes), 3)
        self.assertEqual(new_nodes[0].text, "This is a ")
        self.assertEqual(new_nodes[0].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[1].text, "test")
        self.assertEqual(new_nodes[1].text_type, TextType.BOLD)
        self.assertEqual(new_nodes[2].text, " node")
        self.assertEqual(new_nodes[2].text_type, TextType.TEXT)

    def test_case_start(self):
        old_nodes = [TextNode("*This is a test* node", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "*", TextType.BOLD)
        self.assertEqual(len(new_nodes), 2)
        self.assertEqual(new_nodes[0].text, "This is a test")
        self.assertEqual(new_nodes[0].text_type, TextType.BOLD)
        self.assertEqual(new_nodes[1].text, " node")
        self.assertEqual(new_nodes[1].text_type, TextType.TEXT)

    def test_case_end(self):
        old_nodes = [TextNode("This is a test* node*", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "*", TextType.BOLD)
        self.assertEqual(len(new_nodes), 2)
        self.assertEqual(new_nodes[0].text, "This is a test")
        self.assertEqual(new_nodes[0].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[1].text, " node")
        self.assertEqual(new_nodes[1].text_type, TextType.BOLD)

    def test_case_multiple(self):
        old_nodes = [
            TextNode("This is a *test* node with *multiple* delimiters", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "*", TextType.BOLD)
        self.assertEqual(len(new_nodes), 5)
        self.assertEqual(new_nodes[0].text, "This is a ")
        self.assertEqual(new_nodes[0].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[1].text, "test")
        self.assertEqual(new_nodes[1].text_type, TextType.BOLD)
        self.assertEqual(new_nodes[2].text, " node with ")
        self.assertEqual(new_nodes[2].text_type, TextType.TEXT)
        self.assertEqual(new_nodes[3].text, "multiple")
        self.assertEqual(new_nodes[3].text_type, TextType.BOLD)
        self.assertEqual(new_nodes[4].text, " delimiters")
        self.assertEqual(new_nodes[4].text_type, TextType.TEXT)

    def test_case_no_delimiter(self):
        old_nodes = [TextNode("This is a test node", TextType.TEXT)]
        new_nodes = split_nodes_delimiter(old_nodes, "*", TextType.BOLD)
        self.assertEqual(len(new_nodes), 1)
        self.assertEqual(new_nodes[0].text, "This is a test node")
        self.assertEqual(new_nodes[0].text_type, TextType.TEXT)

    def test_case_uneven_delimiter(self):
        old_nodes = [TextNode("This is a *test node", TextType.TEXT)]
        with self.assertRaises(ValueError):
            split_nodes_delimiter(old_nodes, "*", TextType.BOLD)


if __name__ == "__main__":
    unittest.main()
