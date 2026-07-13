import unittest
from block import BlockType, block_to_block_type 


class TestBlock(unittest.TestCase):
    def test_eq_ord(self):
        mkdn = """1. this is ordered
        23. this ordered too"""
        self.assertEqual(block_to_block_type(mkdn), BlockType.ORDERED_LIST)

    def test_eq_unord(self):
        mkdn = """- this is unordered
        - this is unordered too"""
        self.assertEqual(block_to_block_type(mkdn), BlockType.UNORDERED_LIST)
        
    def test_eq_quote(self):
        mkdn = """> This is what the cool kids do 
        """
        self.assertEqual(block_to_block_type(mkdn), BlockType.QUOTE)
 
    def test_eq_heading(self):
        mkdn = """# Title 
        """
        self.assertEqual(block_to_block_type(mkdn), BlockType.HEADING)

    def test_eq_heading_2(self):
        mkdn = """## Subtitle 
        """
        self.assertEqual(block_to_block_type(mkdn), BlockType.HEADING)
        
    def test_eq_para(self):
        mkdn = """shooting the s**t 
        """
        self.assertEqual(block_to_block_type(mkdn), BlockType.PARAGRAPH)
    def test_eq_code(self):
        mkdn = """```
        a = 2
        b = 3
        ```
        """
        self.assertEqual(block_to_block_type(mkdn), BlockType.CODE)
        
if __name__ == "__main__":
    unittest.main()
