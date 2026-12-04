import unittest
from model import *

class ModelTest(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(simulate([1,1,1,1],2)["cycles"],3)

if __name__ == "__main__": unittest.main()
