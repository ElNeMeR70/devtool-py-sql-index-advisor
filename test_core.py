import unittest
from core import analyze_sql

class TestSqlAdvisor(unittest.TestCase):
    def test_index_recommendation(self):
        res = analyze_sql("SELECT * FROM invoices WHERE account_id = 10 AND state = 'open' ORDER BY issued_at DESC")
        self.assertEqual(res["table"], "invoices")
        self.assertIn("CREATE INDEX CONCURRENTLY idx_invoices_account_id_state_issued_at", res["suggested_index"])
        self.assertTrue(len(res["issues"]) >= 1)

if __name__ == "__main__":
    unittest.main()
