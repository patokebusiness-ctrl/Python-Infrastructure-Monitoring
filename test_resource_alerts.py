import unittest
from resource_alerts import classify_usage

class TestResourceAlerts(unittest.TestCase):

    def test_normal(self):
        self.assertEqual(classify_usage(70), "NORMAL")

    def test_warning(self):
        self.assertEqual(classify_usage(85), "WARNING")

    def test_critical(self):
        self.assertEqual(classify_usage(95), "CRITICAL")

    def test_unavailable(self):
        self.assertEqual(classify_usage(None), "REVIEW")

if __name__ == "__main__":
    unittest.main()
