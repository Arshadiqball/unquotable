import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import licenserag

class LicenseRagTests(unittest.TestCase):
    def test_quotable_license_is_returned(self):
        chunks = []
        licenserag.add_chunk(chunks, "Ports are documented", "MIT")
        hits = licenserag.retrieve(chunks, "ports")
        self.assertEqual(hits[0]["license"], "mit")

    def test_non_quotable_license_is_hidden(self):
        chunks = []
        licenserag.add_chunk(chunks, "Ports are documented", "all-rights-reserved")
        self.assertEqual(licenserag.retrieve(chunks, "ports"), [])

    def test_license_is_casefolded(self):
        chunks = []
        licenserag.add_chunk(chunks, "Public notes", "Public-Domain")
        self.assertEqual(licenserag.retrieve(chunks, "public")[0]["license"], "public-domain")

    def test_blank_term_rejected(self):
        with self.assertRaises(ValueError):
            licenserag.retrieve([], " ")

if __name__ == "__main__":
    unittest.main()
