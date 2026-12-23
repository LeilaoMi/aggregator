import os
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")


def pins(name):
    out = {}
    with open(os.path.join(ROOT, name)) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "==" in line:
                pkg, ver = line.split("==", 1)
                out[pkg.lower()] = ver
    return out


class RequirementsSyncTest(unittest.TestCase):
    def test_ci_subset_matches_production_versions(self):
        prod, ci = pins("requirements.txt"), pins("requirements-ci.txt")
        self.assertTrue(ci, "requirements-ci.txt 为空")
        for pkg, ver in ci.items():
            self.assertEqual(prod.get(pkg), ver, f"{pkg} 两清单版本漂移")


if __name__ == "__main__":
    unittest.main()
