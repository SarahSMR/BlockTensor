# test_blocktensor.py
"""
Tests for BlockTensor module.
"""

import unittest
from blocktensor import BlockTensor

class TestBlockTensor(unittest.TestCase):
    """Test cases for BlockTensor class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockTensor()
        self.assertIsInstance(instance, BlockTensor)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockTensor()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
