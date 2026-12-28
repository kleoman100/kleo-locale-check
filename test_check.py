import unittest
from check import compare, unique


class Tests(unittest.TestCase):
    def issue(self, a, b):
        return compare({"k": a}, {"k": b})[0]["issue"]

    def test_order(self):
        self.assertEqual(compare({"a": "{x} {{y}}"}, {"a": "{{ y }} {x}"}), [])

    def test_style(self):
        self.assertEqual(self.issue("{x}", "{{x}}"), "placeholder")

    def test_count(self):
        self.assertEqual(self.issue("{x}{x}", "{x}"), "placeholder")

    def test_blank(self):
        self.assertEqual(self.issue("Save", "  "), "blank")

    def test_paths(self):
        self.assertEqual(compare({"a/b": {"~": "v"}}, {}),
                         [{"path": "/a~1b/~0", "issue": "missing"}])

    def test_extra(self):
        self.assertEqual(compare({}, {"k": "v"})[0]["issue"], "extra")

    def test_types(self):
        with self.assertRaises(ValueError):
            compare({"a": []}, {})

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            unique([("x", ""), ("x", "")])
