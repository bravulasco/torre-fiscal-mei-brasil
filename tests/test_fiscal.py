import unittest
from fiscal_mei import analyze_fiscal_health


class TestFiscalMei(unittest.TestCase):
    def test_fator_r_anexo_iii(self):
        out = analyze_fiscal_health(64800.0, 19000.0)
        self.assertEqual(out["pct_used"], 80.0)
        self.assertEqual(out["remaining_brl"], 16200.0)
        self.assertTrue(out["fator_r_ok"])
        self.assertIn("Anexo III", out["simples_anexo"])

    def test_fator_r_anexo_v(self):
        out = analyze_fiscal_health(100000.0, 10000.0)
        self.assertFalse(out["fator_r_ok"])
        self.assertIn("Anexo V", out["simples_anexo"])


if __name__ == "__main__":
    unittest.main()
