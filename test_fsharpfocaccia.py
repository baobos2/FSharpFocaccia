# test_fsharpfocaccia.py
"""
Tests for FSharpFocaccia module.
"""

import unittest
from fsharpfocaccia import FSharpFocaccia

class TestFSharpFocaccia(unittest.TestCase):
    """Test cases for FSharpFocaccia class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = FSharpFocaccia()
        self.assertIsInstance(instance, FSharpFocaccia)
        
    def test_run_method(self):
        """Test the run method."""
        instance = FSharpFocaccia()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
