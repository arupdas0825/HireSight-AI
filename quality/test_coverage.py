import unittest
from server.app.services.ats_service import assess


class Coverage(unittest.TestCase):
    def test_terms(self):
        self.assertEqual(assess("Python Python", "Python SQL")["score"], 50)
        self.assertEqual(assess("JavaScript", "Java")["score"], 0)
        self.assertEqual(assess("c++ C# Node.js", "C# C++ node.js")["score"], 100)

    def test_empty(self):
        for pair in [("", "Python"), ("Python", ""), ("", "and")]:
            self.assertFalse(assess(*pair)["ats_friendly"])
            self.assertEqual(assess(*pair)["score"], 0)
