import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "subscribe"))


class SmokeTest(unittest.TestCase):
    def test_core_modules_import(self):
        for name in ("utils", "logger", "urlvalidator", "outbound", "clash", "workflow", "pipeline"):
            with self.subTest(module=name):
                __import__(name)


if __name__ == "__main__":
    unittest.main()
