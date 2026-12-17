import unittest
import pandas as pd
from support_system import clean_text, classify_category, classify_priority, process_records

class TestSupportSystem(unittest.TestCase):
    def test_clean_text(self):
        self.assertEqual(clean_text("  HELLO   World "), "hello world")

    def test_payment_category(self):
        self.assertEqual(classify_category("I was charged twice and need a refund"), "Payment")

    def test_delivery_category(self):
        self.assertEqual(classify_category("My parcel is delayed"), "Delivery")

    def test_high_priority(self):
        self.assertEqual(classify_priority("The item is unsafe to use"), "High")

    def test_process_records(self):
        sample = pd.DataFrame([{
            "customer_id":"T1","customer_name":"Test","query_category":"Payment",
            "complaint_priority":"High","complaint_text":"I was charged twice",
            "customer_rating":1
        }])
        result = process_records(sample)
        self.assertEqual(result.iloc[0]["python_category"], "Payment")
        self.assertEqual(result.iloc[0]["python_priority"], "High")

if __name__ == "__main__":
    unittest.main()
