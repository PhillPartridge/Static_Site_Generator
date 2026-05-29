import unittest
from generate_page import extract_title


class TestGeneratePage(unittest.TestCase):
    def test_extract_header_simple(self):
        md = "# This Header"
        extract = extract_title(md)
        self.assertEqual(extract, "This Header")

    def test_hash_in_middle_of_text(self):
        md = "some text\nanother line of text\n# This Header"
        extract = extract_title(md)
        self.assertEqual(extract, "This Header")

    def test_extract_header_too_many_hashes(self):
        md = "##### This Header"
        with self.assertRaises(Exception):
            extract_title(md)

    def test_extract_no_hash(self):
        md = "     This Header"
        with self.assertRaises(Exception):
            extract_title(md)


if __name__ == "__main__":
    unittest.main()
