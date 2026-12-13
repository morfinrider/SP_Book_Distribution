import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "backend"))


class UIBrandingTests(unittest.TestCase):
    def test_overview_omits_daily_figures_caption(self):
        source = (ROOT / "Haribol_Book_Distribution.py").read_text(encoding="utf-8")

        self.assertNotIn("Daily figures for", source)
        self.assertNotIn("legacy imports use catalogue prices.", source)

    def test_preserved_branding_remains_in_source(self):
        source = (ROOT / "Haribol_Book_Distribution.py").read_text(encoding="utf-8")

        self.assertIn("Haribol_Book_Distribution", source)
        self.assertIn("A thoughtful way to track every book shared.", source)
        self.assertIn(
            "Actually producing and distributing books is our most important engagement, ",
            source,
        )
        self.assertIn(
            "(Letter to: Tamala Krsna — Bhaktivedanta Manor 27 July, 1973)",
            source,
        )
        self.assertIn("Hare Krishna Hare Krishna,<br>", source)
        self.assertIn("Rama Rama, Hare Hare", source)
        self.assertTrue((ROOT / "assets" / "Srila_Prabhupada.jpeg").is_file())

    def test_ui_palette_contains_requested_foundation(self):
        from book_sales.ui_theme import PALETTE, build_css

        css = build_css()

        self.assertEqual(PALETTE["forest"], "#164B38")
        self.assertEqual(PALETTE["deep"], "#205C46")
        self.assertEqual(PALETTE["gold"], "#D6AD58")
        self.assertEqual(PALETTE["cream"], "#F7F8F5")
        for token in ("--green-950:#164B38", "--green-900:#205C46", "--gold:#D6AD58", "--off-white:#F7F8F5"):
            self.assertIn(token, css)
        self.assertIn("Poppins", css)
        self.assertIn("Inter", css)

    def test_component_html_escapes_untrusted_text(self):
        from book_sales.ui_components import delta_tone, kpi_card_html, readiness_summary_html

        self.assertEqual(delta_tone("+14 vs prior day"), "up")
        self.assertEqual(delta_tone("₹-50.00 vs prior day"), "down")
        self.assertEqual(delta_tone("+0 vs prior day"), "flat")

        card = kpi_card_html("<b>x</b>", "<i>1</i>", "book", "green", delta="+1 vs prior day")
        self.assertNotIn("<b>x</b>", card)
        self.assertIn("&lt;b&gt;x&lt;/b&gt;", card)
        _, lowest = readiness_summary_html(
            {}, [{"book": "<script>", "language": "", "available": "3", "stock": 3, "status": "Warning"}]
        )
        self.assertNotIn("<script>", lowest)


if __name__ == "__main__":
    unittest.main()
