# test_blockforge.py
"""
Tests for blockforge module.
"""

import unittest
from blockforge import blockforge

class Testblockforge(unittest.TestCase):
    """Test cases for blockforge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = blockforge()
        self.assertIsInstance(instance, blockforge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = blockforge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
